class DatabaseOperations:
    def __init__(self, db_connection):
        self.connection = db_connection.connection  # Use the actual pyodbc connection

    def insert_record(self, table_name, record):
        columns = ', '.join(record.keys())
        placeholders = ', '.join(['?' for _ in record])
        values = tuple(record.values())
        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        cursor = self.connection.cursor()
        cursor.execute(query, values)
        self.connection.commit()
        cursor.close()

    def update_record(self, table, data, condition):
        cursor = self.connection.cursor()
        set_clause = ', '.join([f"{key} = ?" for key in data.keys()])
        sql = f"UPDATE {table} SET {set_clause} WHERE {condition}"
        cursor.execute(sql, tuple(data.values()))
        self.connection.commit()
        cursor.close()

    def delete_record(self, table, condition):
        cursor = self.connection.cursor()
        sql = f"DELETE FROM {table} WHERE {condition}"
        cursor.execute(sql)
        self.connection.commit()
        cursor.close()

    def fetch_records(self, table, condition=None):
        cursor = self.connection.cursor()
        sql = f"SELECT * FROM {table}"
        if condition:
            sql += f" WHERE {condition}"
        cursor.execute(sql)
        results = cursor.fetchall()
        cursor.close()
        return results