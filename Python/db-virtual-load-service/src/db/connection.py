from typing import Optional

import pyodbc


class DatabaseConnection:
    def __init__(self, config: dict):
        self.server: str = config["server"]
        self.database: str = config["database"]
        self.username: str = config["username"]
        self.password: str = config["password"]
        self.driver: str = config.get("driver", "{ODBC Driver 17 for SQL Server}")
        self.connection: Optional[pyodbc.Connection] = None

    def connect(self) -> pyodbc.Connection:
        if self.connection:
            return self.connection
        conn_str = (
            f"DRIVER={self.driver};"
            f"SERVER={self.server};"
            f"DATABASE={self.database};"
            f"UID={self.username};"
            f"PWD={self.password};"
        )
        self.connection = pyodbc.connect(conn_str)
        return self.connection

    def get_cursor(self) -> pyodbc.Cursor:
        if not self.connection:
            self.connect()
        return self.connection.cursor()

    def close(self) -> None:
        if self.connection:
            self.connection.close()
            self.connection = None
