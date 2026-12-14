#!/usr/bin/env bash
# run-chain.sh — run a chain of generated bash jobs in dependency order and
# record every event in the workspace run ledger. Installed by
# /setup-xiuqi-workspace for the bash job runner; see
# .xiuqi-agent-skills/doc/jobs.md for how to write a chain and read the ledger.
#
# usage: run-chain.sh [-j max_parallel] <runs/<batch>/chain.tsv>
#
# chain.tsv rows (tab-separated, '#' lines ignored):
#   <id> <scope> <absolute workdir> <script, relative to workdir> <deps: id,id or ->
set -uo pipefail

usage() { echo "usage: run-chain.sh [-j max_parallel] <chain.tsv>" >&2; exit 2; }
die() { echo "run-chain.sh: $*" >&2; exit 2; }

max=1
while getopts j: opt; do
  case $opt in j) max=$OPTARG ;; *) usage ;; esac
done
shift $((OPTIND - 1))
[[ $# -eq 1 ]] || usage
[[ $max =~ ^[1-9][0-9]*$ ]] || die "-j takes a positive integer"
[[ -f $1 ]] || die "chain file not found: $1"

chain=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
batch_dir=$(dirname "$chain")
batch=$(basename "$batch_dir")
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ledger=${XP_RUN_LEDGER:-$(dirname "$here")/runs.tsv}
state_dir=$batch_dir/state

declare -A scope workdir script deps state pidof
order=()
while IFS=$'\t' read -r id sc wd sp dp || [[ -n ${id:-} ]]; do
  [[ -z $id || $id == \#* ]] && continue
  [[ -z ${state[$id]+x} ]] || die "duplicate job id: $id"
  [[ $id =~ ^[A-Za-z0-9._-]+$ ]] || die "job id must match [A-Za-z0-9._-]+: $id"
  [[ $wd == /* ]] || die "job $id: workdir must be absolute: $wd"
  [[ -f $wd/$sp ]] || die "job $id: script not found: $wd/$sp"
  scope[$id]=$sc workdir[$id]=$wd script[$id]=$sp deps[$id]=${dp:--}
  state[$id]=pending
  order+=("$id")
done < "$chain"
[[ ${#order[@]} -gt 0 ]] || die "chain has no jobs: $chain"

for id in "${order[@]}"; do
  [[ ${deps[$id]} == - ]] && continue
  IFS=, read -ra ds <<< "${deps[$id]}"
  for d in "${ds[@]}"; do
    [[ -n ${state[$d]+x} ]] || die "job $id: unknown dependency: $d"
  done
done

# Walk dependency paths before claiming the batch or submitting any jobs.
declare -A visited
check_dependencies() {
  local id=$1 dep
  local -a producers
  case ${visited[$id]:-} in
    done) return ;;
    visiting) die "dependency cycle: ${2#* / } / $id" ;;
  esac
  visited[$id]=visiting
  if [[ ${deps[$id]} != - ]]; then
    IFS=, read -ra producers <<< "${deps[$id]}"
    for dep in "${producers[@]}"; do
      check_dependencies "$dep" "$2 / $id"
    done
  fi
  visited[$id]=done
}
for id in "${order[@]}"; do
  check_dependencies "$id" ""
done

mkdir -- "$state_dir" || die "cannot claim batch state directory: $state_dir"

# record <event> <job> <pid> <exit> <note>
record() {
  local id=$2 line
  line=$(printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s' "$(date -Is)" "$1" \
    "$batch" "$id" "${scope[$id]}" "${workdir[$id]}" "${script[$id]}" "$3" "$4" "$5")
  append_record "$line" 9>>"$ledger" && return 0
  printf 'run-chain.sh: ledger failure for %s/%s event %s (pid=%s exit=%s note=%s) at %s\n' \
    "$batch" "$id" "$1" "$3" "$4" "$5" "$ledger" >&2
  ((cancelling)) || cancel_chain 1 "ledger failure"
}

append_record() {
  flock 9 || return 1
  [[ -s $ledger ]] || printf 'time\tevent\tbatch\tjob\tscope\tworkdir\tscript\tpid\texit\tnote\n' >&9 || return 1
  printf '%s\n' "$1" >&9
}

# Prints ok, wait, or fail for a pending job's producers.
dep_status() {
  local d s=ok
  [[ ${deps[$1]} == - ]] && { echo ok; return; }
  IFS=, read -ra ds <<< "${deps[$1]}"
  for d in "${ds[@]}"; do
    case ${state[$d]} in
      ok) ;;
      fail | skip | cancel) echo fail; return ;;
      *) s=wait ;;
    esac
  done
  echo "$s"
}

running=0
launch() {
  local id=$1 stem=${script[$1]%.*}
  # Give the job and its descendants a process group owned by this runner.
  set -m
  (
    set +m
    cd "${workdir[$id]}" || exit
    XP_JOB_ID="$batch/$id" bash "${script[$id]}" > "$stem.out" 2> "$stem.err"
    echo $? > "$state_dir/$id.exit"
  ) &
  pidof[$id]=$!
  set +m
  state[$id]=running
  running=$((running + 1))
  record start "$id" "${pidof[$id]}" - -
}

cancel_chain() {
  local id status=$1 reason=$2
  cancelling=1
  for id in "${order[@]}"; do
    [[ ${state[$id]} == running ]] || continue
    kill -TERM -- "-${pidof[$id]}" 2>/dev/null || :
  done
  for attempt in {1..20}; do
    local alive=0
    for id in "${order[@]}"; do
      [[ ${state[$id]} == running ]] || continue
      kill -0 -- "-${pidof[$id]}" 2>/dev/null && alive=1
    done
    ((alive)) || break
    sleep 0.1
  done
  for id in "${order[@]}"; do
    if [[ ${state[$id]} == running ]]; then
      kill -KILL -- "-${pidof[$id]}" 2>/dev/null || :
      wait "${pidof[$id]}" 2>/dev/null || :
    fi
    case ${state[$id]} in
      running | pending)
        state[$id]=cancel
        record cancel "$id" "${pidof[$id]:--}" - "$reason" ;;
    esac
  done
  exit "$status"
}
# Defer cleanup until any in-flight launch has registered its process group.
cancelling=0
cancel_requested=0
trap 'cancel_requested=1' TERM INT

for id in "${order[@]}"; do
  record submit "$id" $$ - "deps=${deps[$id]}"
done

while :; do
  ((cancel_requested)) && cancel_chain 143 "chain cancelled"
  active=0
  # Reap finished jobs first so their slots and dependents free up this pass.
  for id in "${order[@]}"; do
    [[ ${state[$id]} == running ]] || continue
    pid=${pidof[$id]}
    if [[ -s $state_dir/$id.exit ]]; then
      wait "$pid" 2>/dev/null
      ec=$(< "$state_dir/$id.exit")
      if [[ $ec == 0 ]]; then state[$id]=ok; else state[$id]=fail; fi
      running=$((running - 1))
      record end "$id" "$pid" "$ec" -
    elif [[ -z $(ps -o stat= -p "$pid" 2>/dev/null | grep -v '^Z') ]]; then
      wait "$pid" 2>/dev/null
      state[$id]=fail
      running=$((running - 1))
      record end "$id" "$pid" "?" "job process ended without an exit status"
    else
      active=1
    fi
  done
  # Skip jobs whose producers failed, repeating so skips cascade; then launch.
  changed=1
  while ((changed)); do
    changed=0
    for id in "${order[@]}"; do
      [[ ${state[$id]} == pending ]] || continue
      case $(dep_status "$id") in
        fail)
          state[$id]=skip
          changed=1
          record skip "$id" - - "dependency did not succeed" ;;
        ok)
          ((cancel_requested)) && cancel_chain 143 "chain cancelled"
          ((running < max)) && launch "$id"
          active=1 ;;
        wait) active=1 ;;
      esac
    done
  done
  ((cancel_requested)) && cancel_chain 143 "chain cancelled"
  ((active)) || break
  sleep 5 & wait $!
done

for id in "${order[@]}"; do
  [[ ${state[$id]} == ok ]] || exit 1
done
exit 0
