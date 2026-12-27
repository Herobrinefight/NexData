"""Generate local fictional fixtures for the test suite from source."""
from pathlib import Path
import json
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    for name in ("make_persona", "make_device", "make_activity", "make_recordings"):
        subprocess.run([sys.executable, "-m", f"samples.{name}"], cwd=root, check=True)
    from app import pipeline

    inputs = sorted((root / "samples").glob("persona_*"))
    result = pipeline.run(inputs)
    if result["errors"]:
        raise RuntimeError("Synthetic fixture generation produced parser errors")
    out = root / "mock" / "findings.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Synthetic fixtures prepared.")


if __name__ == "__main__":
    main()
