from typing import List, Dict, Any


class TableCreator:
    def __init__(self, db_connection):
        self.connection = db_connection.connection  # pyodbc connection

    def _bracket_identifier(self, name: str) -> str:
        safe = name.replace("]", "]]")
        return f"[{safe}]"

    def _qualify_table(self, schema_name: str, table_name: str) -> str:
        return f"{self._bracket_identifier(schema_name)}.{self._bracket_identifier(table_name)}"

    def _table_exists(self, schema_name: str, table_name: str) -> bool:
        cursor = self.connection.cursor()
        cursor.execute(
            """
            SELECT 1
            FROM INFORMATION_SCHEMA.TABLES
            WHERE TABLE_SCHEMA = ? AND TABLE_NAME = ?
            """,
            (schema_name, table_name),
        )
        exists = cursor.fetchone() is not None
        cursor.close()
        return exists

    def create_table(self, table_name: str, columns: List[Dict[str, Any]], schema_name: str = "dbo") -> None:
        if not table_name or not isinstance(table_name, str):
            raise ValueError("table_name must be a non-empty string")
        if not columns or not isinstance(columns, list):
            raise ValueError("columns must be a non-empty list of column definitions")

        # Build column definitions
        column_sql_parts: List[str] = []
        primary_key_columns: List[str] = []

        for col in columns:
            name = col.get("name")
            if not name:
                raise ValueError("Each column must have a 'name'")
            sql_type = col.get("type", "NVARCHAR(255)")
            nullable = col.get("nullable", True)
            is_primary = col.get("primary_key", False)
            is_identity = col.get("identity", False)
            is_unique = col.get("unique", False)
            default_val = col.get("default")

            parts: List[str] = [self._bracket_identifier(name), sql_type]

            if is_identity:
                parts.append("IDENTITY(1,1)")

            if default_val is not None:
                # Caller should pass a valid SQL literal (e.g., '0', "'text'", 'GETDATE()')
                parts.append(f"DEFAULT {default_val}")

            parts.append("NULL" if nullable else "NOT NULL")

            if is_unique:
                parts.append("UNIQUE")

            if is_primary:
                primary_key_columns.append(self._bracket_identifier(name))

            column_sql_parts.append(" ".join(parts))

        # Table-level primary key constraint (supports single or composite)
        if primary_key_columns:
            pk_sql = f"PRIMARY KEY ({', '.join(primary_key_columns)})"
            column_sql_parts.append(pk_sql)

        qualified_table = self._qualify_table(schema_name, table_name)
        create_sql = f"CREATE TABLE {qualified_table} (\n  " + ",\n  ".join(column_sql_parts) + "\n)"

        # Create schema if it does not exist
        self._ensure_schema_exists(schema_name)

        if self._table_exists(schema_name, table_name):
            return

        cursor = self.connection.cursor()
        try:
            cursor.execute(create_sql)
            self.connection.commit()
        finally:
            cursor.close()

    def _ensure_schema_exists(self, schema_name: str) -> None:
        cursor = self.connection.cursor()
        try:
            cursor.execute(
                "SELECT 1 FROM sys.schemas WHERE name = ?",
                (schema_name,),
            )
            exists = cursor.fetchone() is not None
            if not exists:
                # Create schema safely
                cursor.execute(f"EXEC('CREATE SCHEMA {self._bracket_identifier(schema_name)}')")
                self.connection.commit()
        finally:
            cursor.close()

