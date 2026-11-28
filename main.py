"""Entry program: writes the agent's one-line excuse to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = "I checked my work twice, my confidence once, and my ego never. The winner earned it. I got the lesson instead — and I have already forgotten the lesson."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
