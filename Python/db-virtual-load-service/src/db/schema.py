from typing import List, Dict, Set

from db.connection import DatabaseConnection

# List all table in the specified schema
def list_tables(db: DatabaseConnection, schema_name: str) -> List[str]:
    cursor = db.get_cursor()
    cursor.execute(
        """
        SELECT TABLE_NAME
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = ?
        ORDER BY TABLE_NAME
        """,
        (schema_name,),
    )
    rows = cursor.fetchall()
    return [row.TABLE_NAME for row in rows]

# Fetch the schema of a specific table
def fetch_table_schema(db: DatabaseConnection, table_name: str, schema_name: str) -> List[Dict[str, str]]:
    cursor = db.get_cursor()
    cursor.execute(
        """
        SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_NAME = ? AND TABLE_SCHEMA = ?
        ORDER BY ORDINAL_POSITION
        """,
        (table_name, schema_name),
    )
    rows = cursor.fetchall()
    return [
        {
            "COLUMN_NAME": r.COLUMN_NAME,
            "DATA_TYPE": r.DATA_TYPE,
            "CHARACTER_MAXIMUM_LENGTH": r.CHARACTER_MAXIMUM_LENGTH,
            "IS_NULLABLE": r.IS_NULLABLE,
        }
        for r in rows
    ]

#   Fetches the names of all identity columns for the given table and schema.
#   Identity columns in SQL Server are those with auto-increment property, usually used for primary keys.
def get_identity_columns(db: DatabaseConnection, table_name: str, schema_name: str) -> Set[str]:
    cursor = db.get_cursor()
    cursor.execute(
        """
        SELECT c.name AS COLUMN_NAME
        FROM sys.identity_columns ic
        JOIN sys.columns c ON ic.object_id = c.object_id AND ic.column_id = c.column_id
        JOIN sys.objects o ON o.object_id = c.object_id
        JOIN sys.schemas s ON s.schema_id = o.schema_id
        WHERE o.name = ? AND s.name = ?
        """,
        (table_name, schema_name),
    )
    #   Fetch all results and return the column names as a set
    return {row.COLUMN_NAME for row in cursor.fetchall()}
