#!/usr/bin/env python3
"""Check the repository invariants stated in docs/development.md.

Run with python3 scripts/check_skills.py. Add --check-install to test clean
full and subset installs with npx.
Exits 0 when every check passes and reports failures as "<path>: <problem>".
The source checks require only Python's standard library and Git.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUPS = ("main_workflow", "external_tools", "experimental", "slide_skills", "portable_skills")
PLUGIN_JSON = ".claude-plugin/plugin.json"

# `/<name>` tokens in backticks that are allowed although no skill in this
# repository has that name. Add a short reason for each entry.
SLASH_ALLOWLIST = set()

# Single-component directory names resemble invocations. Match the entire
# code span in one document so commands with arguments still get checked.
SLASH_PATH_EXEMPTIONS = {
    ("main_workflow/setup-xiuqi-workspace/references/cornell-biohpc.md", "/workdir"),
    ("main_workflow/setup-xiuqi-workspace/templates/doc/tmp.md", "/tmp"),
}

# Files whose links are placeholders to be filled in by the user of the
# template, as (tracked path, exact link target) pairs. Keep this narrow: add
# the specific target, never a whole file or directory.
TEMPLATE_LINK_EXEMPTIONS = set()

FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
CODE_SPAN_RE = re.compile(r"`([^`\n]+)`")
LINK_RE = re.compile(r"\[[^\]\n]*\]\(\s*(<[^>\n]*>|[^)\s]+)(?:\s+\"[^\"\n]*\")?\s*\)")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$")
SLASH_RE = re.compile(r"^/([A-Za-z0-9][A-Za-z0-9_-]*)(?:\s.*)?$")
KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
IMPLICIT_RE = re.compile(r"^\s*allow_implicit_invocation:\s*([^\s#]+)", re.M)

problems = []


def report(path, problem):
    problems.append(f"{path}: {problem}")


def rel(path):
    return Path(path).relative_to(ROOT).as_posix()


def read_text(path):
    return Path(path).read_text(encoding="utf-8")


def unfenced_lines(text):
    """Yield (line number, line) for lines outside fenced code blocks."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE_RE.match(line)
        if fence is None:
            if match:
                fence = match.group(1)
            else:
                yield number, line
        elif match and match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence):
            if not line.strip().strip(fence[0]):
                fence = None


def body_lines(text):
    """Like unfenced_lines, but also skip leading YAML frontmatter."""
    lines = text.splitlines()
    skip = 0
    if lines and lines[0].strip() == "---":
        for index in range(1, len(lines)):
            if lines[index].strip() == "---":
                skip = index + 1
                break
    for number, line in unfenced_lines(text):
        if number > skip:
            yield number, line


def parse_frontmatter(text):
    """Return top-level frontmatter keys as a dict, or None when absent."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None
    fields = {}
    index = 1
    while index < end:
        match = KEY_RE.match(lines[index])
        index += 1
        if not match:
            continue
        key, value = match.group(1), match.group(2).strip()
        if re.fullmatch(r"[>|][+-]?", value) or value == "":
            block = []
            while index < end and (not lines[index].strip() or lines[index][0] in " \t"):
                block.append(lines[index].strip())
                index += 1
            value = " ".join(part for part in block if part)
        elif len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        fields[key] = value.strip()
    return fields


def slugify(heading):
    """GitHub heading slug: lowercase, drop punctuation, spaces to hyphens."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = text.replace("`", "").replace("*", "").strip().lower()
    return "".join(
        "-" if ch == " " else ch for ch in text if ch.isalnum() or ch in " -_"
    )


_anchor_cache = {}


def anchors(path):
    if path not in _anchor_cache:
        seen = {}
        found = set()
        for _, line in body_lines(read_text(path)):
            match = HEADING_RE.match(line)
            if not match:
                continue
            slug = slugify(match.group(1))
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            found.add(slug if count == 0 else f"{slug}-{count}")
        _anchor_cache[path] = found
    return _anchor_cache[path]


def find_skills():
    """Return {repo-relative skill dir: SKILL.md path} under the groups."""
    skills = {}
    for group in GROUPS:
        for dirpath, dirnames, filenames in os.walk(ROOT / group):
            dirnames[:] = sorted(d for d in dirnames if d != ".git")
            if "SKILL.md" in filenames:
                skills[rel(dirpath)] = Path(dirpath) / "SKILL.md"
    return skills


def check_manifest(skills):
    try:
        manifest = json.loads(read_text(ROOT / PLUGIN_JSON))
    except (OSError, ValueError) as error:
        report(PLUGIN_JSON, f"cannot read manifest: {error}")
        return
    entries = manifest.get("skills") if isinstance(manifest, dict) else None
    if not isinstance(entries, list):
        report(PLUGIN_JSON, "`skills` is missing or not an array")
        return
    listed = set()
    for entry in entries:
        if not isinstance(entry, str) or not entry.startswith("./"):
            report(PLUGIN_JSON, f"skills entry {entry!r} is not a `./<group>/<name>` path")
            continue
        path = entry[2:].rstrip("/")
        if path in listed:
            report(PLUGIN_JSON, f"duplicate skills entry {entry}")
        listed.add(path)
        parts = path.split("/")
        if len(parts) != 2 or parts[0] not in GROUPS:
            report(PLUGIN_JSON, f"skills entry {entry} is not a `./<group>/<name>` path")
        elif not (ROOT / path / "SKILL.md").is_file():
            report(PLUGIN_JSON, f"skills entry {entry} has no SKILL.md")
    for path in sorted(set(skills) - listed):
        report(path, f"has SKILL.md but is not listed in {PLUGIN_JSON} `skills`")


def check_skill(skill_dir, skill_md):
    """Check frontmatter and openai.yaml; return the skill's name."""
    path = rel(skill_md)
    dir_name = Path(skill_dir).name
    fields = parse_frontmatter(read_text(skill_md))
    if fields is None:
        report(path, "does not start with YAML frontmatter")
        fields = {}
    else:
        if not fields.get("name"):
            report(path, "frontmatter has no `name`")
        elif fields["name"] != dir_name:
            report(path, f"frontmatter name `{fields['name']}` differs from directory `{dir_name}`")
        if not fields.get("description"):
            report(path, "frontmatter has no non-empty `description`")

    yaml_path = ROOT / skill_dir / "agents" / "openai.yaml"
    if not yaml_path.is_file():
        report(skill_dir, "missing agents/openai.yaml")
        return dir_name
    values = IMPLICIT_RE.findall(read_text(yaml_path))
    disabled = fields.get("disable-model-invocation", "").lower() == "true"
    if disabled and values != ["false"]:
        report(
            rel(yaml_path),
            "SKILL.md sets `disable-model-invocation: true` but "
            "`allow_implicit_invocation: false` is not set",
        )
    if not disabled and "false" in values:
        report(
            rel(yaml_path),
            "sets `allow_implicit_invocation: false` but SKILL.md does not set "
            "`disable-model-invocation: true`",
        )
    return dir_name


def check_dependencies(skill_md, names):
    """Validate the repository's flat, string-valued metadata convention."""
    in_metadata = False
    keys = set()
    for number, line in enumerate(read_text(skill_md).splitlines()[1:], 2):
        if line.strip() == "---":
            break
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line[0].isspace():
            in_metadata = line.rstrip() == "metadata:"
        if not re.match(r"^\s*(?:xiuqi|xp)-(?:requires|optional)[^\s:]*\s*:", line):
            continue
        where = f"{rel(skill_md)}:{number}"
        field = re.fullmatch(
            r'  (xiuqi-(?:requires|optional)(?:-[a-z0-9]+)*): "([a-z0-9-]+(?: [a-z0-9-]+)*)"',
            line.rstrip(),
        )
        if not in_metadata or not field:
            report(where, 'invalid dependency field, expected metadata entry like '
                          '  xiuqi-requires: "skill-name"')
            continue
        key, value = field.groups()
        if key in keys:
            report(where, f"duplicate dependency field `{key}`")
        keys.add(key)
        seen = set()
        for name in value.split():
            if name not in names:
                report(where, f"unknown dependency `{name}`")
            if name == skill_md.parent.name:
                report(where, "self-dependency")
            if name in seen:
                report(where, f"duplicate dependency `{name}`")
            seen.add(name)


def is_placeholder(target):
    return (
        target.startswith("<")
        or any(ch in target for ch in "<>{}")
        or "..." in target
        or "…" in target
    )


def check_links(md_path, root, skill_root=None):
    if not md_path.is_file():
        return
    md_rel = md_path.relative_to(root).as_posix()
    for number, line in body_lines(read_text(md_path)):
        line = CODE_SPAN_RE.sub("`", line)
        for match in LINK_RE.finditer(line):
            target = match.group(1)
            if re.match(r"(?i)(https?://|mailto:)", target):
                continue
            if is_placeholder(target) or (md_rel, target) in TEMPLATE_LINK_EXEMPTIONS:
                continue
            where = f"{md_rel}:{number}"
            file_part, _, anchor = target.partition("#")
            if file_part:
                resolved = (md_path.parent / file_part.replace("%20", " ")).resolve()
                if skill_root and resolved != skill_root and skill_root not in resolved.parents:
                    report(where, f"link `{target}` leaves its skill directory. "
                                  "Refer to the installed skill by name.")
                    continue
                if not resolved.exists():
                    report(where, f"broken link `{target}`: no such file or directory")
                    continue
            else:
                resolved = md_path
            if anchor and resolved.is_file() and resolved.suffix.lower() == ".md":
                if anchor.lower() not in anchors(resolved):
                    report(where, f"broken link `{target}`: no heading `#{anchor}` in target")


def check_slash_refs(md_rel, known):
    for number, line in body_lines(read_text(ROOT / md_rel)):
        for span in CODE_SPAN_RE.findall(line):
            span = span.strip()
            if (md_rel, span) in SLASH_PATH_EXEMPTIONS:
                continue
            match = SLASH_RE.match(span)
            if match and match.group(1) not in known:
                report(
                    f"{md_rel}:{number}",
                    f"`/{match.group(1)}` is not a skill in this repository "
                    "(add to SLASH_ALLOWLIST if external)",
                )


def tracked_markdown():
    try:
        out = subprocess.run(
            ["git", "ls-files", "-z", "--", "*.md"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as error:
        report(".", f"cannot list tracked Markdown files with git: {error}")
        return []
    return sorted(name for name in out.split("\0") if name)


def check_installed_helpers(installed, workspace):
    """Exercise installed scripts and their bundled assets from outside each skill."""
    config = dict(
        managers=["uv"], python="uv", binary=None, shipped={}, local=[],
        data="path", root=workspace, runner="bash", host="local slide deck", credit=False,
    )
    probes = [
        ("google-slide-deck/scripts/template_slide.py",
         ["title", "welcome01", "--title", "Hello"], None,
         lambda result: result[0]["createSlide"]["objectId"] == "welcome01"),
        ("setup-xiuqi-workspace/scripts/render.py", [workspace], json.dumps(config),
         lambda result: "`xp-pipeline-tools`" in result["doc/environment.md"]["content"]
         and result["bin/run-chain.sh"]["content"].startswith("#!")),
    ]
    for script, args, stdin, verify in probes:
        try:
            output = subprocess.run(
                [sys.executable, installed / script, *args], input=stdin, cwd=workspace,
                check=True, capture_output=True, text=True, timeout=30,
            )
            if not verify(json.loads(output.stdout)):
                report(script, "unexpected installed helper output")
        except subprocess.CalledProcessError as error:
            report(script, f"installed helper failed: {error.stderr.strip()}")
        except (OSError, subprocess.TimeoutExpired, ValueError, LookupError, TypeError) as error:
            report(script, f"installed helper check failed: {error}")


def check_install(selection, expected):
    label = f"npx skills install ({', '.join(selection)})"
    with tempfile.TemporaryDirectory(prefix="xiuqi-agent-skills-install-") as workspace:
        try:
            result = subprocess.run(
                ["npx", "--yes", "skills@latest", "add", str(ROOT), "--skill",
                 *selection, "--agent", "*", "--yes"],
                cwd=workspace, env={**os.environ, "DISABLE_TELEMETRY": "1"},
                check=True, capture_output=True, text=True, timeout=120,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            report(label, str(error))
            return
        except subprocess.CalledProcessError as error:
            report(label, f"installer exited {error.returncode}\n{error.stdout}{error.stderr}")
            return

        installed = Path(workspace) / ".agents" / "skills"
        actual = {path.parent.name for path in installed.glob("*/SKILL.md")}
        if actual != expected:
            report(label, f"expected {sorted(expected)}, found {sorted(actual)}\n{result.stdout}")
            return
        for name in sorted(actual):
            skill_root = installed / name
            for md_path in sorted(skill_root.rglob("*.md")):
                check_links(md_path, installed, skill_root.resolve())
        if selection == ["*"]:
            check_installed_helpers(installed, workspace)
        print(f"Checked {label}: {len(actual)} installed skill(s).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-install", action="store_true", help="run clean npx installs")
    args = parser.parse_args()
    skills = find_skills()
    check_manifest(skills)
    dirs_by_name = {}
    for skill_dir, skill_md in sorted(skills.items()):
        name = check_skill(skill_dir, skill_md)
        dirs_by_name.setdefault(name, []).append(skill_dir)
    for name, dirs in dirs_by_name.items():
        if len(dirs) > 1:
            report(", ".join(dirs), f"duplicate installed skill name `{name}`")
    names = set(dirs_by_name)
    for skill_md in skills.values():
        check_dependencies(skill_md, names)

    slash_files = {rel(path) for path in skills.values()}
    for md_rel in tracked_markdown():
        skill_dir = "/".join(Path(md_rel).parts[:2])
        skill_root = ROOT / skill_dir if skill_dir in skills else None
        check_links(ROOT / md_rel, ROOT, skill_root)
        if skill_root and (ROOT / md_rel).is_file():
            slash_files.add(md_rel)

    known = names | SLASH_ALLOWLIST
    if (ROOT / "README.md").is_file():
        slash_files.add("README.md")
    slash_files.update(rel(path) for path in (ROOT / "docs").glob("*.md"))
    for md_rel in sorted(slash_files):
        check_slash_refs(md_rel, known)

    if args.check_install and not problems:
        check_install(["*"], names)
        check_install(["align-to-plan"], {"align-to-plan"})

    for line in problems:
        print(line)
    print(f"Checked {len(skills)} skills: {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
