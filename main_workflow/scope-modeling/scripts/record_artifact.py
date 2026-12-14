"""Register a verified artifact in the owning scope checkout."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import parse_qs, urlsplit


def git(root, *args):
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True)


def google_resource(value):
    """Return the resource type and ID for supported artifact links."""
    if re.search(r"[\s\x00-\x1f]", value):
        return None
    url = urlsplit(value)
    if url.scheme != "https":
        return None
    if url.netloc == "docs.google.com":
        match = re.fullmatch(
            r"/(presentation|document|spreadsheets)/d/([A-Za-z0-9_-]+)"
            r"(?:/(?:edit|view|preview|present))?/?", url.path
        )
        if match:
            return match.groups()
    elif url.netloc == "drive.google.com":
        match = re.fullmatch(r"/file/d/([A-Za-z0-9_-]+)(?:/(?:view|preview|edit))?/?", url.path)
        if match:
            return "file", match[1]
        match = re.fullmatch(r"/drive/folders/([A-Za-z0-9_-]+)/?", url.path)
        if match:
            return "folder", match[1]
        if url.path == "/open":
            ids = parse_qs(url.query, keep_blank_values=True).get("id", [])
            if len(ids) == 1 and re.fullmatch(r"[A-Za-z0-9_-]+", ids[0]):
                return "open", ids[0]
    return None


def read_lock(lock, key):
    """Validate the entry being revised without rechecking unrelated artifacts."""
    if not lock.exists():
        return {}
    try:
        entries = json.loads(lock.read_text())
    except ValueError as exc:
        raise ValueError(f"Invalid {lock.name}: {exc}") from exc
    if not isinstance(entries, dict):
        raise ValueError(f"Invalid {lock.name}: expected a JSON object")
    if key in entries:
        entry = entries[key]
        if not isinstance(entry, dict) or ("path" in entry) == ("url" in entry):
            raise ValueError(f"Invalid {lock.name}: {key!r} needs exactly one path or URL")
        for field in ("path", "url", "materials_path"):
            if field in entry and not (isinstance(entry[field], str) and entry[field].strip()):
                raise ValueError(f"Invalid {lock.name}: {key!r} needs a non-empty {field}")
    return entries


def record(root, key, kind, value, materials_path=None, *, relocate=False):
    root = root.resolve()
    checkout = git(root, "rev-parse", "--show-toplevel")
    if checkout.returncode or Path(checkout.stdout.strip()) != root:
        raise ValueError("Supply the owning scope repository root")
    if kind == "path":
        path = Path(value)
        if path.is_absolute() or ".." in path.parts or path == Path("."):
            raise ValueError("Supply a scope-relative payload path")
        payload = (root / path).resolve(strict=True)
        payload.relative_to(root)
        if git(root, "check-ignore", "-q", "--", value).returncode:
            raise ValueError("Payload must be ignored")
        tracked = git(root, "ls-files", "--", value)
        if tracked.returncode or tracked.stdout:
            raise ValueError("Payload contains tracked files")
    else:
        resource = google_resource(value)
        if resource is None:
            raise ValueError("Supply a Google Drive artifact URL with a resource ID")

    if materials_path is not None:
        parts = materials_path.split("/")
        if any(part in {"", ".", ".."} for part in parts) or "\\" in materials_path or "://" in materials_path:
            raise ValueError("Supply a workspace-relative, slash-separated materials directory")

    lock = root / "artifact_lock.json"
    directory = os.open(root, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        entries = read_lock(lock, key)
        existing = entries.get(key, {})
        if key in entries and not relocate and existing.get(kind) != value:
            if (kind == "url" and resource[0] == "presentation"
                    and google_resource(existing.get("url", "")) == resource):
                value = existing["url"]
            else:
                raise ValueError(
                    f"Artifact {key!r} already has a different locator. "
                    "Reuse it or pass --relocate for an intentional change."
                )
        entry = {kind: value}
        if materials_path is None:
            materials_path = existing.get("materials_path")
        if materials_path is not None:
            entry["materials_path"] = materials_path
        entries[key] = entry
        with tempfile.NamedTemporaryFile(mode="w", dir=root, delete=False) as tmp:
            json.dump(entries, tmp, sort_keys=True, indent=2)
            tmp.write("\n")
        os.replace(tmp.name, lock)
        staged = git(root, "add", "--", lock.name)
        if staged.returncode:
            raise ValueError(staged.stderr.strip())
        changes = git(root, "diff", "--cached", "--quiet", "--", lock.name)
        if changes.returncode == 0:
            return
        if changes.returncode != 1:
            raise ValueError(changes.stderr.strip())
        commit = git(root, "commit", "--only", "-m", f"Register artifact: {key}", "--", lock.name)
        if commit.returncode:
            raise ValueError(commit.stderr.strip() or commit.stdout.strip())
    finally:
        os.close(directory)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("key")
    parser.add_argument("kind", choices=["path", "url"])
    parser.add_argument("value")
    parser.add_argument("--materials-path", help="Abstract workspace data path to presentation materials")
    parser.add_argument("--relocate", action="store_true", help="Replace an existing artifact locator")
    args = parser.parse_args()
    try:
        record(args.root, args.key, args.kind, args.value, args.materials_path, relocate=args.relocate)
    except (ValueError, OSError, TypeError) as exc:
        parser.exit(1, f"{exc}\n")
