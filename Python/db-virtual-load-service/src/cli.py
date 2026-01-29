import sys
from typing import List, Dict

from config.settings import DB_CONFIG, DEFAULT_SCHEMA, LOAD_DEFAULTS
from db.connection import DatabaseConnection
from db.schema import list_tables, fetch_table_schema, get_identity_columns
# from db.operations import insert_fake_records
from load.generator import run_insert_load

# Print table schema in a readable format
def pretty_print_schema(columns: List[Dict[str, str]]) -> None:
    print("\nTable Schema:")
    for col in columns:
        name = col["COLUMN_NAME"]
        dtype = col["DATA_TYPE"]
        maxlen = col.get("CHARACTER_MAXIMUM_LENGTH")
        nullable = col["IS_NULLABLE"]
        extra = f", max_len={maxlen}" if maxlen is not None else ""
        print(f"- {name}: {dtype}{extra}, nullable={nullable}")


def main() -> None:
    print("Connecting to database...")
    db = DatabaseConnection(DB_CONFIG)
    db.connect()

    try:
        schema_name = DEFAULT_SCHEMA
        tables = list_tables(db, schema_name)
        if not tables:
            print(f"No tables found under schema '{schema_name}'. Exiting.")
            return

        print(f"\nTables under schema '{schema_name}':")
        for idx, t in enumerate(tables, start=1):
            print(f"{idx}. {t}")

        selected = input("\nEnter table name (or table number): ").strip()
        if selected.isdigit():
            num = int(selected)
            if num < 1 or num > len(tables):
                print("Invalid selection.")
                return
            table_name = tables[num - 1]
        else:
            table_name = selected
            if table_name not in tables:
                print(f"Table '{table_name}' not found under schema '{schema_name}'.")
                return

        columns = fetch_table_schema(db, table_name, schema_name)
        pretty_print_schema(columns)

        identity_cols = get_identity_columns(db, table_name, schema_name)
        if identity_cols:
            print(f"\nIdentity columns (auto-generated, excluded from inserts): {', '.join(identity_cols)}")

        # try:
        #     n = int(input("\nHow many fake rows to insert? [default 1]: ") or "1")
        #     if n < 1:
        #         print("Nothing to insert.")
        #         return
        # except ValueError:
        #     print("Invalid number.")
        #     return

      #  inserted = insert_fake_records(db, table_name, schema_name, columns, identity_cols, n)
      #  print(f"Inserted {inserted} rows into {schema_name}.{table_name}.")

        run_load = input("\nRun virtual load test for inserts? (y/N): ").strip().lower() == "y"
        if run_load:
            default_req = LOAD_DEFAULTS.get("NUM_REQUESTS", 10)
            default_workers = LOAD_DEFAULTS.get("MAX_WORKERS", 2)
            try:
                num_requests = int(input(f"Total requests [default {default_req}]: ") or str(default_req))
                max_workers = int(input(f"Parallel workers [default {default_workers}]: ") or str(default_workers))
            except ValueError:
                print("Invalid input for load parameters.")
                return
            run_insert_load(DB_CONFIG, table_name, schema_name, columns, identity_cols, num_requests, max_workers)

    finally:
        db.close()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAborted by user.")
        sys.exit(1)
