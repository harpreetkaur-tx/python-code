class SchemaFetcher:
    def __init__(self, db_connection):
        self.connection = db_connection.connection  # Use the actual pyodbc connection

    def fetch_schema(self, table_name, schema_name):
        cursor = self.connection.cursor()
        query = (
            "SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE "
            "FROM INFORMATION_SCHEMA.COLUMNS "
            "WHERE TABLE_NAME = ? AND TABLE_SCHEMA = ?"
        )
        cursor.execute(query, (table_name, schema_name))
        schema = cursor.fetchall()
        cursor.close()
        return schema