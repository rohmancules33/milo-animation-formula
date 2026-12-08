import os
from pathlib import Path

formula = Path(__file__).with_name("formula.txt").read_text(encoding="utf-8")
if not 1 <= len(formula) <= 1000:
    raise SystemExit(f"formula must be 1-1000 chars, got {len(formula)}")
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(formula, encoding="utf-8")
