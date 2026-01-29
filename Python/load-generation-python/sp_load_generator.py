import pyodbc
from faker import Faker
from concurrent.futures import ThreadPoolExecutor
import time

# 1. Configuration
SQL_SERVER = 'TXCHD-LAP-264'            # your SQL server IP
DATABASE = 'test'                       # your database name      
USERNAME = 'sa'                         # your SQL server username
PASSWORD = 'Manveer@0211'               # your SQL server password
PROC_NAME = 'insertUser'                # e.g., insertUser
NUM_REQUESTS = 1                      # Total virtual hits
MAX_WORKERS = 1                      # Parallel threads

# 2. Setup Faker for dummy data
fake = Faker()
 
# 3. Connection String
conn_str = (
    f"Driver={{ODBC Driver 17 for SQL Server}};"
    f"Server={SQL_SERVER};"
    f"Database={DATABASE};"
    f"UID={USERNAME};"
    f"PWD={PASSWORD};"
)
 
# 4. Function to call stored procedure with dummy data
def call_sp():
    try:
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
 
        cursor.execute("SELECT @@VERSION")
        version = cursor.fetchone()[0]
        print(f"Version: {version}")
 
        # Example: Generate dummy values for SP parameters
        name = fake.name()
        email = fake.email()
        age = fake.random_int(min=18, max=65)
 
        # # Print the fake data before hitting SP
        print(f"[DATA] Name: {name}, Email: {email}, Age: {age}")
 
        # # Call stored procedure
        cursor.execute(f"EXEC {PROC_NAME} ?, ?, ?", name, email, age)
 
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"[ERROR] {e}")
 
# 5. Virtual Load Generator
def generate_load():
    print(f"Starting virtual load test with {NUM_REQUESTS} requests using {MAX_WORKERS} workers...")
    start = time.time()
 
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        for _ in range(NUM_REQUESTS):
            executor.submit(call_sp)
 
    print(f"Completed in {time.time() - start:.2f} seconds.")
 
# 6. Run
if __name__ == "__main__":
    generate_load()