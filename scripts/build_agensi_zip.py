#!/usr/bin/env python3
"""Build a clean Agensi single-skill ZIP with SKILL.md at archive root.
Run from repository root: python scripts/build_agensi_zip.py
Standard library only. Does not access the network or execute packaged code.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib

ROOT=Path(__file__).resolve().parents[1]
VERSION="2.4.0"
FILES=[
 "SKILL.md","README.md","CHANGELOG.md",
 "scripts/clean_candles.py","scripts/indicators.py",
 "docs/PRODUCT_SPEC.md","docs/AGENSI_LISTING.md",
 "templates/market-report.md",
 "tests/acceptance_checklist.md","tests/test_indicators.py","tests/test_calendar.py"
]
OUT=ROOT/"dist"/("jarvis-quant-intelligence-"+VERSION+".zip")

def main():
    missing=[p for p in FILES if not (ROOT/p).is_file()]
    if missing:
        raise SystemExit("Missing required package files: "+", ".join(missing))
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(OUT,"w",ZIP_DEFLATED) as z:
        for rel in FILES:
            z.write(ROOT/rel,arcname=rel)
    digest=hashlib.sha256(OUT.read_bytes()).hexdigest()
    with ZipFile(OUT,"r") as z:
        names=z.namelist()
        bad=[n for n in names if n.startswith("/") or ".." in Path(n).parts]
        if "SKILL.md" not in names or bad:
            raise SystemExit("Archive validation failed")
    print("Package:",OUT)
    print("Files:",len(FILES))
    print("Bytes:",OUT.stat().st_size)
    print("SHA256:",digest)
    print("Root SKILL.md: verified")

if __name__=="__main__":
    main()
