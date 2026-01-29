class DatabaseService:
    def __init__(self, db_connection):
        self.db_connection = db_connection


    def create(self, table, data):
        with self.db_connection.connect() as conn:
            columns = ', '.join(data.keys())
            placeholders = ', '.join(['%s'] * len(data))
            sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
            conn.execute(sql, tuple(data.values()))

    def read(self, table, conditions=None):
        with self.db_connection.connect() as conn:
            sql = f"SELECT * FROM {table}"
            if conditions:
                sql += " WHERE " + ' AND '.join([f"{key}=%s" for key in conditions.keys()])
                return conn.execute(sql, tuple(conditions.values())).fetchall()
            return conn.execute(sql).fetchall()

    def update(self, table, data, conditions):
        with self.db_connection.connect() as conn:
            set_clause = ', '.join([f"{key}=%s" for key in data.keys()])
            condition_clause = ' AND '.join([f"{key}=%s" for key in conditions.keys()])
            sql = f"UPDATE {table} SET {set_clause} WHERE {condition_clause}"
            conn.execute(sql, tuple(data.values()) + tuple(conditions.values()))

    def delete(self, table, conditions):
        with self.db_connection.connect() as conn:
            condition_clause = ' AND '.join([f"{key}=%s" for key in conditions.keys()])
            sql = f"DELETE FROM {table} WHERE {condition_clause}"
            conn.execute(sql, tuple(conditions.values()))