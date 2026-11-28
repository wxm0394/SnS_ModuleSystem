#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify byte-level parity of compiled ModuleSystem .txt outputs against saved hashes."""

import argparse
import difflib
import hashlib
import json
import sys
from pathlib import Path

MS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(MS_DIR))

from module_info import export_dir  # noqa: E402

MANIFEST_PATH = MS_DIR / "tests" / "baseline_hashes.json"
DEFAULT_BASELINE_DIR = Path("/tmp/sns_rebuilt_baseline_txt")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot(baseline_dir: Path) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    txt_files = sorted(p for p in baseline_dir.iterdir() if p.is_file() and p.suffix == ".txt")
    data = {
        p.name: {"size": p.stat().st_size, "sha256": sha256_file(p)}
        for p in txt_files
    }
    MANIFEST_PATH.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"[verify_parity] Recorded {len(data)} files to {MANIFEST_PATH}")


def verify(out_dir: Path, baseline_dir: Path) -> int:
    if not MANIFEST_PATH.exists():
        print(f"[verify_parity] Missing manifest: {MANIFEST_PATH}", file=sys.stderr)
        return 2
    expected = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    diffs = []
    for name, meta in sorted(expected.items()):
        target = out_dir / name
        if not target.exists():
            if name in ("game_variables.txt", "map.txt", "postfx.txt"):
                continue
            diffs.append((name, "missing"))
            continue
        size = target.stat().st_size
        digest = sha256_file(target)
        if size != meta["size"] or digest != meta["sha256"]:
            diffs.append((name, f"size {size} vs {meta['size']}, sha {digest[:12]} vs {meta['sha256'][:12]}"))

    print(f"[verify_parity] txt_files={len(expected)}, byte_diffs={len(diffs)}")
    for name, info in diffs:
        print(f"  DIFF {name}: {info}")
        ref = baseline_dir / name
        target = out_dir / name
        if ref.exists() and target.exists():
            r_lines = ref.read_text(encoding="utf-8", errors="replace").splitlines()
            t_lines = target.read_text(encoding="utf-8", errors="replace").splitlines()
            for line in list(difflib.unified_diff(r_lines, t_lines, fromfile=f"baseline/{name}", tofile=f"out/{name}", n=2))[:40]:
                print("   ", line)
    return 1 if diffs else 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", action="store_true", help="Write baseline hash manifest from --baseline-dir")
    parser.add_argument("--baseline-dir", type=Path, default=DEFAULT_BASELINE_DIR)
    parser.add_argument("--out-dir", type=Path, default=Path(export_dir))
    args = parser.parse_args()
    if args.snapshot:
        snapshot(args.baseline_dir)
        return 0
    return verify(args.out_dir, args.baseline_dir)


if __name__ == "__main__":
    raise SystemExit(main())
