## DB Virtual Load Service (SQLite/SQL Server via ODBC)

This service lets you:

- Connect to SQL Server using ODBC
- Browse schema: list tables and view a table's columns
- Choose a table and insert Faker-generated dummy data
- Generate virtual load (multi-threaded) that performs rapid inserts

### Quick start

1) Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
.venv\\Scripts\\activate
```

2) Install dependencies

```bash
pip install -r requirements.txt
```

3) Configure connection in `src/config/settings.py` (or via environment variables `DB_SERVER`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD`).

4) Run the CLI

```bash
python src/cli.py
```

You will see:
- A list of tables under schema `dbo`
- Prompt to select a table, show its columns
- Prompt to insert N fake rows
- Optionally, run a virtual load test (concurrent inserts)

### Load generator
The load generator uses Python threads. It opens separate DB connections per thread for safety. Configure defaults in `src/config/settings.py`.

### Notes
- Uses `pyodbc` with `ODBC Driver 17 for SQL Server`. Ensure the ODBC driver is installed on your system.
- Faker mappings are heuristic (based on SQL type and column name). Adjust `src/utils/faker_factory.py` if needed.

