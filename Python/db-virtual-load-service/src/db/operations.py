from typing import List, Dict, Set

from db.connection import DatabaseConnection
from utils.faker_factory import generate_value


def insert_records(db: DatabaseConnection, table_name: str, schema_name: str, rows: List[Dict[str, object]]) -> int:
    if not rows:
        return 0
    cursor = db.get_cursor()
    qualified = f"[{schema_name}].[{table_name}]"
    columns = list(rows[0].keys())
    placeholders = ", ".join(["?"] * len(columns))
    cols_sql = ", ".join([f"[{c}]" for c in columns])
    sql = f"INSERT INTO {qualified} ({cols_sql}) VALUES ({placeholders})"
    for row in rows:
        values = [row[c] for c in columns]
        cursor.execute(sql, values)
    db.connection.commit()
    return len(rows)


# def insert_fake_records(
#     db: DatabaseConnection,
#     table_name: str,
#     schema_name: str,
#     columns: List[Dict[str, str]],
#     identity_columns: Set[str],
#     num_rows: int,
# ) -> int:
#     rows: List[Dict[str, object]] = []
#     for _ in range(num_rows):
#         row: Dict[str, object] = {}
#         for col in columns:
#             name = col["COLUMN_NAME"]
#             if name in identity_columns:
#                 continue  # skip identity columns
#             dtype = col["DATA_TYPE"]
#             maxlen = col.get("CHARACTER_MAXIMUM_LENGTH")
#             row[name] = generate_value(name, dtype, maxlen)
#         rows.append(row)
#         # ✅ Print fake data before inserting
#     print(f"Generated Fake Records for table '{table_name}':")
#     for r in rows:
#         print(r)
#     return insert_records(db, table_name, schema_name, rows)
