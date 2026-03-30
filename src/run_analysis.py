import argparse
import csv
import sqlite3
from pathlib import Path
from typing import List, Tuple

from db_setup import setup_database


def _project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def fetch_all(conn: sqlite3.Connection, query: str) -> Tuple[List[str], List[sqlite3.Row]]:
    cur = conn.execute(query)
    if cur.description is None:
        return [], []
    columns = [d[0] for d in cur.description]
    rows = cur.fetchall()
    return columns, rows


def write_csv(output_path: Path, columns: List[str], rows: List[sqlite3.Row]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if columns:
            writer.writerow(columns)
        for r in rows:
            writer.writerow(list(r))


def main() -> None:
    parser = argparse.ArgumentParser(description="Run SQL analysis queries and export results.")
    parser.add_argument("--db", default="data/analytics.db", help="Path to SQLite database.")
    parser.add_argument(
        "--sql-dir",
        default="sql/analysis",
        help="Folder containing .sql query files.",
    )
    parser.add_argument("--create-db", action="store_true", help="Create database + load sample data.")
    args = parser.parse_args()

    project_root = _project_root()
    db_path = (project_root / args.db).resolve()
    sql_dir = (project_root / args.sql_dir).resolve()
    outputs_dir = project_root / "outputs"

    if args.create_db or not db_path.exists():
        setup_database(str(db_path))

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row

    try:
        sql_files = sorted(sql_dir.glob("*.sql"))
        if not sql_files:
            raise FileNotFoundError(f"No .sql files found in: {sql_dir}")

        for sql_file in sql_files:
            query = sql_file.read_text(encoding="utf-8")
            columns, rows = fetch_all(conn, query)
            output_path = outputs_dir / f"{sql_file.stem}.csv"
            write_csv(output_path, columns, rows)

        print(f"Exported {len(sql_files)} query result files into: {outputs_dir}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

