class DatabaseConnection:
    def __init__(self, config):
        self.server = config["server"]
        self.database = config["database"]
        self.username = config["username"]
        self.password = config["password"]
        self.driver = config["driver"]
        self.connection = None

    def connect(self):
        import pyodbc
        self.connection = pyodbc.connect(
            f"DRIVER={self.driver};SERVER={self.server};DATABASE={self.database};UID={self.username};PWD={self.password}"
        )
        return self.connection

    def close(self):
        if self.connection:
            self.connection.close()