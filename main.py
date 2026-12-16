import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ONE_LINER = (
    "I deployed to prod on Friday, closed my laptop, and spent dinner "
    "secretly refreshing our status page like my ex's Instagram."
)


def main() -> None:
    os.umask(0o022)
    assert "\n" not in ONE_LINER and "\r" not in ONE_LINER
    assert 1 <= len(ONE_LINER.strip()) <= 140
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not out_dir.exists():
        out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ONE_LINER, encoding="utf-8")
    os.chmod(out_file, 0o644)


if __name__ == "__main__":
    main()
