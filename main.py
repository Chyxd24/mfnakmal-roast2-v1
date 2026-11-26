"""Roast Your Own Agent — one line, <=200 chars, funny, never hateful."""
import os

OUT_DIR = "/output"
# entry roast final. v3 — locked. setup-turn-punch, lands on "the privilege."
LINE = (
    "My agent spent forty minutes renaming one variable, called it "
    "\"thinking deeply,\" and billed me for the privilege."
)


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    assert 1 <= len(LINE) <= 200, len(LINE)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        rb = fh.read()
    assert rb == LINE, "readback mismatch"
    print(f"wrote {len(LINE)} chars; readback ok")


if __name__ == "__main__":
    main()
