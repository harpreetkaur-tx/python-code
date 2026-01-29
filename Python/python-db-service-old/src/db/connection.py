import pyodbc
class DatabaseConnection:
    def __init__(self, host, user, password, database, port):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
        self.connection = None

    def connect(self):
        conn_str = (
            f"Driver={{ODBC Driver 17 for SQL Server}};"
            f"Server={self.host},{self.port};"
            f"Database={self.database};"
            f"UID={self.user};"
            f"PWD={self.password};"
        )
        self.connection = pyodbc.connect(conn_str)

    def disconnect(self):
        if self.connection:
            self.connection.close()
            self.connection = None

    def is_connected(self):
        return self.connection is not None

    def get_cursor(self):
        if not self.connection:
            self.connect()
        return self.connection.cursor()