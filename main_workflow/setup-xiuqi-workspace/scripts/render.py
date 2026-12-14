"""Preview workspace rules from confirmed JSON without installing them."""

import argparse
import difflib
import json
from pathlib import Path
import re
import sys


TEMPLATES = Path(__file__).resolve().parents[1] / "templates"


def template(path):
    return (TEMPLATES / path).read_text(encoding="utf-8")


ORDER = ("uv", "conda", "docker")


def assignments(config):
    shipped = config["shipped"]
    seen = set()
    options = {"manager", "notes", "previous"}
    for line in template("doc/environment/catalog.md").splitlines()[2:]:
        name, provides, skills = (item.strip() for item in line.strip("|").split("|"))
        name = name.strip("`")
        seen.add(name)
        override = shipped.get(name, {})
        if not isinstance(override, dict) or override.keys() - options:
            raise ValueError(f"invalid shipped settings for {name}")
        yield dict(override, name=name, kind="python", provides=provides, skills=skills)
    unknown = shipped.keys() - seen
    if unknown:
        raise ValueError(f"unknown shipped environments: {sorted(unknown)}")
    for row in config["local"]:
        name = row["name"]
        if name in seen or row.keys() - options - {"name", "kind", "provides", "skills"}:
            raise ValueError(f"duplicate environment or unknown fields for {name}")
        seen.add(name)
        yield row


def environment(config):
    available = [m for m in ORDER if m in config["managers"]]
    if not isinstance(config["managers"], list) or len(available) != len(config["managers"]):
        raise ValueError("invalid or duplicate managers")
    choices = {"python": {"uv", "conda"}, "binary": {"docker", "conda"}}
    for kind, allowed in choices.items():
        choices[kind] = allowed.intersection(available) or {None}
        if config[kind] not in choices[kind]:
            raise ValueError(f"invalid default for {kind}")
    groups = {m: [] for m in ORDER}
    groups[None] = []
    for row in assignments(config):
        manager = row.get("manager", config[row["kind"]])
        if manager not in choices[row["kind"]]:
            raise ValueError(f"invalid manager for {row['name']}")
        for field, value in row.items():
            if field == "manager":
                continue
            if not isinstance(value, str) or re.search(r"[\r\n]|(?<!\\)\|", value):
                raise ValueError(f"invalid Markdown cell for {field}")
        if not row["name"].strip() or "`" in row["name"]:
            raise ValueError("expected a bare environment name")
        cells = [f"`{row['name']}`", row["provides"], row["skills"], row.get("notes", "—")]
        if manager is None:
            previous = row.get("previous")
            cells.extend([f"`{row['kind']}`", f"`{previous}`" if previous else "—"])
        groups[manager].append("| " + " | ".join(cells) + " |")

    sections = []
    for manager, rows in groups.items():
        if not rows:
            continue
        if manager is None:
            header = (
                "### Unavailable environments\n\n"
                "| Environment | Provides | Skills | Notes | Kind | Previous manager |\n"
                "| --- | --- | --- | --- | --- | --- |"
            )
        else:
            header = template(f"doc/environment/{manager}.md").rstrip()
        sections.append("\n".join([header, *rows]))
    rule = template("doc/environment.md")
    for kind in ("python", "binary"):
        value = f"`{config[kind]}`" if config[kind] else "none"
        rule = rule.replace("{{" + kind.upper() + "_DEFAULT}}", value)
    names = ", ".join(f"`{m}`" for m in available)
    return rule.replace("{{AVAILABLE_MANAGERS}}", names or "none").replace(
        "{{ENVIRONMENTS}}", "\n\n".join(sections)
    )


def candidates(config):
    expected = {
        "managers",
        "python",
        "binary",
        "shipped",
        "local",
        "host",
        "credit",
        "data",
        "runner",
    }
    if config["data"] == "path":
        expected.add("root")
    if config.keys() != expected:
        raise ValueError(f"missing or unexpected settings: {sorted(config.keys() ^ expected)}")
    if not isinstance(config["local"], list) or not isinstance(config["shipped"], dict):
        raise ValueError("expected a local array and a shipped object")
    if config["host"] not in ("Google Slides", "local slide deck"):
        raise ValueError("invalid slide host")
    if not isinstance(config["credit"], bool):
        raise ValueError("credit must be a boolean")
    data = config["data"]
    runner = config["runner"]
    if data not in ("path", "yulab-data-allocator") or runner not in ("bash", "slurm"):
        raise ValueError("unknown data manager or runner")
    rule = template(f"doc/data.{data}.md")
    if data == "path":
        if not Path(config["root"]).is_absolute() or re.search(r"[\r\n]", config["root"]):
            raise ValueError("expected an absolute data root")
        rule = rule.replace("{{DATA_ROOT}}", config["root"])
    slides = template("doc/slides.md").replace("{{SLIDE_HOST}}", config["host"])
    files = {
        "doc/environment.md": environment(config),
        "doc/data.md": rule,
        "doc/jobs.md": template(f"doc/jobs.{runner}.md"),
        "doc/tmp.md": template("doc/tmp.md"),
        "doc/slides.md": slides.replace("{{REPO_CREDIT}}", "yes" if config["credit"] else "no"),
    }
    if runner == "bash":
        files["bin/run-chain.sh"] = template("bin/run-chain.sh")
    for path, content in files.items():
        if re.search(r"{{.*?}}", content):
            raise ValueError(f"unresolved placeholder in {path}")
    return files


def compare(base, path, content):
    try:
        old = (base / path).read_bytes().decode("utf-8")
    except FileNotFoundError:
        return dict(content=content, status="new")
    if old == content:
        return dict(content=content, status="unchanged")
    diff = difflib.unified_diff(
        old.splitlines(True), content.splitlines(True), "installed/" + path, "candidate/" + path
    )
    return dict(
        content=content,
        status="changed",
        diff="".join(
            line if line.endswith("\n") else line + "\n\\ No newline at end of file\n"
            for line in diff
        ),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    args = parser.parse_args()
    try:
        if not args.workspace.is_dir():
            raise ValueError("expected an existing workspace directory")
        files = candidates(json.load(sys.stdin))
        base = args.workspace / ".xiuqi-agent-skills"
        preview = {p: compare(base, p, value) for p, value in files.items()}
    except (KeyError, TypeError, ValueError, OSError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(preview))


if __name__ == "__main__":
    main()
