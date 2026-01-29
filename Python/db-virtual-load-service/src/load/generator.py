from concurrent.futures import ThreadPoolExecutor
from typing import List, Dict, Set
import time

from db.connection import DatabaseConnection
from db.operations import insert_records
from utils.faker_factory import generate_value


def _build_fake_row(columns: List[Dict[str, str]], identity_columns: Set[str]) -> Dict[str, object]:
    row: Dict[str, object] = {}
    for col in columns:
        name = col["COLUMN_NAME"]
        if name in identity_columns:
            continue
        dtype = col["DATA_TYPE"]
        maxlen = col.get("CHARACTER_MAXIMUM_LENGTH")
        row[name] = generate_value(name, dtype, maxlen)
    return row

# Run multi-threaded load test to insert fake data into a SQL Server table.
def run_insert_load(
    db_config: dict,
    table_name: str,
    schema_name: str,
    columns: List[Dict[str, str]],
    identity_columns: Set[str],
    num_requests: int,
    max_workers: int,
) -> None:
    start = time.time()
    print(f"Starting insert load: requests={num_requests}, workers={max_workers}")

    def worker() -> None:
        # Each worker uses its own connection for thread-safety
        db = DatabaseConnection(db_config)
        db.connect()
        try:
            row = _build_fake_row(columns, identity_columns)
            print(f"Inserted {row} rows into {schema_name}.{table_name}.")

            insert_records(db, table_name, schema_name, [row])
        finally:
            db.close()

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        for _ in range(num_requests):
            executor.submit(worker)

    duration = time.time() - start
    print(f"Completed in {duration:.2f}s")
