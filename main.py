import os
from pathlib import Path

formula = Path(__file__).with_name("formula.txt").read_text(encoding="utf-8")
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(formula, encoding="utf-8")
