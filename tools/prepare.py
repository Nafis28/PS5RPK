"""Expand the pinned source archives into the locations expected by CMake."""
import hashlib
import json
from pathlib import Path
import shutil
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "vendor"


def prepare():
    if not hasattr(tarfile, "data_filter"):
        raise SystemExit("Use Python 3.12+ or an updated Python 3.11 with tarfile.data_filter")
    for relative, spec in json.loads((VENDOR / "sources.json").read_text()).items():
        dest = ROOT / relative
        archive = VENDOR / spec["archive"]
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        if digest != spec["sha256"]:
            raise SystemExit(f"Checksum mismatch for {archive.name}. Restore it from this release.")
        stamp = dest / ".ps5rpk-source"
        if stamp.exists() and stamp.read_text().strip() == digest:
            print("Ready", relative)
            continue
        if dest.exists() and any(dest.iterdir()):
            raise SystemExit(f"{relative} is not empty or belongs to another version. Move it aside before preparing.")
        dest.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            with tarfile.open(archive) as tar:
                tar.extractall(tmp, filter="data")
            folders = list(Path(tmp).iterdir())
            if len(folders) != 1 or not folders[0].name.endswith(spec["commit"]):
                raise SystemExit(f"Unexpected source root for {archive.name}")
            if dest.exists():
                dest.rmdir()
            shutil.move(str(folders[0]), str(dest))
        stamp.write_text(digest + "\n")
        print("Prepared", relative)


if __name__ == "__main__":
    prepare()
