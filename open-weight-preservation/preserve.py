"""Save a selected, revision-pinned snapshot or check it offline."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil

CATALOG = json.loads(Path(__file__).with_name("catalog.json").read_text("utf-8"))


def matches(path, size, expected):
    if not path.is_file() or path.stat().st_size != size:
        return False
    if len(expected) == 64:
        digest = hashlib.sha256()
    else:
        digest = hashlib.sha1(f"blob {size}\0".encode())
    with path.open("rb") as stream:
        while block := stream.read(4 * 1024 * 1024):
            digest.update(block)
    return digest.hexdigest() == expected


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="list",
                        choices=["list", "save", "verify"])
    parser.add_argument("model", nargs="?", choices=CATALOG)
    parser.add_argument("--docs", action="store_true", help="only README.md, LICENSE and RELEASE if present")
    parser.add_argument("--out", type=Path, default=Path("backups"))
    parser.add_argument("--yes", action="store_true", help="skip size confirmation")
    args = parser.parse_args()
    if args.action == "list":
        for key, record in CATALOG.items():
            total = sum(v[0] for v in record["files"].values())
            print(f"{key:12} {total / 1e9:8.2f} GB  {record['repo']}")
        return
    if not args.model:
        parser.error("Choose one model. Run without arguments to list sizes.")
    record = CATALOG[args.model]
    root = args.out / args.model / record["revision"]
    files = {n: v for n, v in record["files"].items()
             if not args.docs or n in ("README.md", "LICENSE", "RELEASE")}
    if not files:
        parser.error("No files selected")
    pending = []
    for name, (size, expected) in files.items():
        path = root / name
        if not path.resolve().is_relative_to(root.resolve()):
            parser.error("Unexpected path")
        if not matches(path, size, expected):
            pending.append(name)
    if pending and args.action == "verify":
        raise SystemExit("Missing or corrupt files:\n" + "\n".join(pending))
    if pending:
        need = sum(files[n][0] for n in pending)
        print(f"{len(pending)} files, up to {need:,} bytes to {root}")
        if not args.yes and input("Download? [y/N] ").strip().lower() != "y":
            return
        root.mkdir(parents=True, exist_ok=True)
        if shutil.disk_usage(root).free < need:
            raise SystemExit("Insufficient free space for the selected files")
        os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
        from huggingface_hub import hf_hub_download
        for name in sorted(pending, key=lambda n: files[n][0]):
            path = root / name
            if path.exists():
                raise SystemExit(f"Move the mismatched file aside before retrying: {path}")
            print(name, flush=True)
            hf_hub_download(record["repo"], name, revision=record["revision"],
                            local_dir=root, token=False)
            if not matches(path, *files[name]):
                raise SystemExit(f"Hash mismatch: {path}")
    print("Verified", len(files), "files", "(docs only)" if args.docs else "(selected snapshot)")


if __name__ == "__main__":
    run()
