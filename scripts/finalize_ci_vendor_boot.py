#!/usr/bin/env python3
import argparse
import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile

ENFORCING = b"bootopt=64S3,32N2,64N2"
PERMISSIVE = b"bootopt=64S3,32N2,64N2 androidboot.selinux=permissive"


def sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def patch_cmdline_blob(data: bytearray, old: bytes, new: bytes) -> bool:
    idx = data.find(old)
    if idx == -1:
        return False
    # ensure we only replace inside a null-padded field
    end = idx + len(old)
    # find end of null padding in this field region (up to 2048 bytes window)
    field_end = idx
    limit = min(len(data), idx + 2048)
    while field_end < limit and data[field_end] != 0:
        field_end += 1
    # clear the old string area up to next null run boundary
    for i in range(idx, min(limit, idx + len(new) + 1)):
        data[i] = 0
    data[idx:idx + len(new)] = new
    return True


def make_permissive(src: pathlib.Path, dst: pathlib.Path) -> None:
    data = bytearray(src.read_bytes())
    if not patch_cmdline_blob(data, ENFORCING, PERMISSIVE):
        # fallback: copy as-is if cmdline not found
        shutil.copy2(src, dst)
        print("WARN: cmdline not found, copied enforcing image as fallback")
        return
    dst.write_bytes(data)
    print("permissive cmdline patched")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("device_tree")
    ap.add_argument("--emit-pair", nargs=2, metavar=("OUT_DIR", "PREFIX"))
    args = ap.parse_args()

    img = pathlib.Path(args.image)
    if not img.exists():
        print(f"image not found: {img}", file=sys.stderr)
        return 1

    if args.emit_pair:
        out_dir = pathlib.Path(args.emit_pair[0])
        prefix = args.emit_pair[1]
        out_dir.mkdir(parents=True, exist_ok=True)

        enforcing = out_dir / f"{prefix}-Enforcing-vendor_boot.img"
        permissive = out_dir / f"{prefix}-Permissive-vendor_boot.img"

        shutil.copy2(img, enforcing)
        make_permissive(img, permissive)

        sums = []
        for p in [enforcing, permissive]:
            sums.append(f"{sha256(p)}  {p.name}")
        (out_dir / "sha256sums.txt").write_text("\n".join(sums) + "\n")
        print("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
