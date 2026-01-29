import os


DB_CONFIG = {
    "server": os.getenv("DB_SERVER", "TXCHD-LAP-264"),
    "database": os.getenv("DB_DATABASE", "test"),
    "username": os.getenv("DB_USERNAME", "sa"),
    "password": os.getenv("DB_PASSWORD", "Manveer@0211"),
    "driver": os.getenv("DB_DRIVER", "{ODBC Driver 17 for SQL Server}"),
}

# Default schema to browse
DEFAULT_SCHEMA = os.getenv("DB_DEFAULT_SCHEMA", "dbo")

# Load generator defaults
LOAD_DEFAULTS = {
    "NUM_REQUESTS": int(os.getenv("LOAD_NUM_REQUESTS", "100")),
    "MAX_WORKERS": int(os.getenv("LOAD_MAX_WORKERS", "10")),
}
