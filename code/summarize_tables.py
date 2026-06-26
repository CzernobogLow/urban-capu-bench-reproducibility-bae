from __future__ import annotations

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = ROOT / "tables"


def main() -> int:
    rows = []
    for path in sorted(TABLE_DIR.glob("*.csv")):
        data = pd.read_csv(path)
        rows.append(
            {
                "table": path.name,
                "rows": len(data),
                "columns": len(data.columns),
                "column_names": ";".join(data.columns),
            }
        )
    out = ROOT / "metadata" / "table_inventory.csv"
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"WROTE {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
