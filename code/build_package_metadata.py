from __future__ import annotations

import csv
import hashlib
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
METADATA_DIR = ROOT / "metadata"
EXCLUDED_SUFFIXES = {".zip"}


def relative_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part == "__pycache__" for part in rel.parts):
            continue
        if path.suffix.lower() in EXCLUDED_SUFFIXES:
            continue
        files.append(rel)
    return sorted(files, key=lambda item: item.as_posix().lower())


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_file_manifest(files: list[Path]) -> None:
    out = METADATA_DIR / "file_manifest.tsv"
    with out.open("w", encoding="utf-8", newline="\n") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["path", "size_bytes", "suffix"])
        for rel in files:
            full = ROOT / rel
            writer.writerow([rel.as_posix(), full.stat().st_size, full.suffix.lower()])


def write_checksums(files: list[Path]) -> None:
    out = METADATA_DIR / "checksums_sha256.tsv"
    checksum_files = [path for path in files if path.as_posix() != "metadata/checksums_sha256.tsv"]
    with out.open("w", encoding="utf-8", newline="\n") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["sha256", "path"])
        for rel in checksum_files:
            writer.writerow([sha256(ROOT / rel), rel.as_posix()])


def write_table_schema() -> None:
    rows: list[dict[str, object]] = []
    for csv_path in sorted((ROOT / "tables").glob("*.csv")):
        data = pd.read_csv(csv_path)
        for column in data.columns:
            rows.append(
                {
                    "table": csv_path.name,
                    "rows": len(data),
                    "column": column,
                    "dtype": str(data[column].dtype),
                    "non_null": int(data[column].notna().sum()),
                }
            )
    pd.DataFrame(rows).to_csv(METADATA_DIR / "table_schema.csv", index=False)


def main() -> int:
    METADATA_DIR.mkdir(parents=True, exist_ok=True)
    files = relative_files()
    write_table_schema()
    files = relative_files()
    write_file_manifest(files)
    write_checksums(files)
    print(f"WROTE metadata for {len(files)} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
