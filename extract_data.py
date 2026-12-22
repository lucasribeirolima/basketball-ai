from pathlib import Path
import py7zr

raw_dir = Path(__file__).resolve().parent / "data" / "raw"

archive_path = next(raw_dir.glob("*.7z"))

with py7zr.SevenZipFile(archive_path, "r") as archive:
    archive.extractall(path=raw_dir)