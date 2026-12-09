import os
from pathlib import Path

LINE = "My ambition filed a ticket labeled cm2p7-beta and marked itself won't-fix."


def lazy_box():
    g = Path("/output")
    if os.name != "nt" and g.is_dir():
        g.mkdir(parents=True, exist_ok=True)
        return g
    d = Path("output")
    d.mkdir(parents=True, exist_ok=True)
    return d


def dump_joke():
    (lazy_box() / "entry.txt").write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    dump_joke()
