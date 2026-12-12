#!/usr/bin/env python3
"""Create real installable pack ZIPs and a project source archive."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent

result = subprocess.run([sys.executable, str(ROOT / "tools/validate_corewars.py")])
if result.returncode:
    raise SystemExit(result.returncode)

def zip_tree(folder: Path, output: Path, arc_prefix=""):
    with ZipFile(output, "w", ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(folder.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
                rel = path.relative_to(folder)
                arc = (Path(arc_prefix) / rel).as_posix() if arc_prefix else rel.as_posix()
                zf.write(path, arc)
        bad = zf.testzip()
        if bad:
            raise RuntimeError(f"Archive CRC verification failed: {bad}")
    print(f"Wrote {output} ({output.stat().st_size:,} bytes)")

zip_tree(ROOT / "Data-Pack", REPO / "Core-Wars-Datapack.zip")
zip_tree(ROOT / "Resource-Pack", REPO / "Core-Wars-Resource-Pack.zip")
zip_tree(ROOT, REPO / "CORE-WARS-COMPLETE.zip", "CORE-WARS-COMPLETE")
