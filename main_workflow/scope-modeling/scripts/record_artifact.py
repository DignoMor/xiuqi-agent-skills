"""Register a verified artifact in the owning scope checkout."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import subprocess
import tempfile
from urllib.parse import urlsplit


def git(root, *args):
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True)


def record(root, key, kind, value):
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
    elif kind == "datapath":
        if any(part in {"", ".", ".."} for part in value.split("/")) or "\\" in value or "://" in value:
            raise ValueError("Supply a machine-independent slash-separated data path")
    else:
        url = urlsplit(value)
        if url.scheme != "https" or url.netloc not in {"docs.google.com", "drive.google.com"} or url.path == "/":
            raise ValueError("Supply the verified Google Drive artifact URL")

    lock = root / "artifact_lock.json"
    directory = os.open(root, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        entries = json.loads(lock.read_text()) if lock.exists() else {}
        entries[key] = {kind: value}
        with tempfile.NamedTemporaryFile(mode="w", dir=root, delete=False) as tmp:
            json.dump(entries, tmp, sort_keys=True, indent=2)
            tmp.write("\n")
        os.replace(tmp.name, lock)
        staged = git(root, "add", "--", lock.name)
        if staged.returncode:
            raise ValueError(staged.stderr.strip())
    finally:
        os.close(directory)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("key")
    parser.add_argument("kind", choices=["path", "url", "datapath"])
    parser.add_argument("value")
    args = parser.parse_args()
    try:
        record(args.root, args.key, args.kind, args.value)
    except (ValueError, OSError, TypeError) as exc:
        parser.exit(1, f"{exc}\n")
