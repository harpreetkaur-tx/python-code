from db.connection import DatabaseConnection
from db.operations import DatabaseOperations
from db.schema import SchemaFetcher
from db.table_service import TableCreator
from config.settings import DB_CONFIG

def main():
    # Initialize database connection
    db_connection = DatabaseConnection(DB_CONFIG)
    db_connection.connect()

    # Create instances of operations, schema fetcher, and table creator
    db_operations = DatabaseOperations(db_connection)
    schema_fetcher = SchemaFetcher(db_connection)
    table_creator = TableCreator(db_connection)

    while True:
        print("\nOptions:")
        print("1. Fetch Schema")
        print("2. Insert Record")
        print("3. Update Record")
        print("4. Delete Record")
        print("5. Create Table")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            table_name = input("Enter table name: ")
            schema_name = input("Enter schema name (e.g., dbo): ")
            schema = schema_fetcher.fetch_schema(table_name, schema_name)
            print("Schema:", schema)

        elif choice == '2':
            table_name = input("Enter table name: ")
            record = input("Enter record data as a dictionary (e.g., {'column1': 'value1', 'column2': 'value2'}): ")
            db_operations.insert_record(table_name, eval(record))
            print("Record inserted.")

        elif choice == '3':
            table_name = input("Enter table name: ")
            record_id = input("Enter record id to update (e.g., id=2): ")
            updated_data = input("Enter updated data as a dictionary: ")
            db_operations.update_record(table_name, eval(updated_data), record_id)
            print("Record updated.")

        elif choice == '4':
            table_name = input("Enter table name: ")
            record_id = input("Enter record ID to delete (e.g., id=1): ")
            db_operations.delete_record(table_name, record_id)
            print("Record deleted.")

        elif choice == '5':
            schema_name = input("Enter schema name (default dbo): ") or "dbo"
            table_name = input("Enter new table name: ")
            print("Enter columns as a list of dicts. Example:")
            print("[{'name': 'id', 'type': 'INT', 'primary_key': True, 'identity': True, 'nullable': False}, {'name': 'name', 'type': 'NVARCHAR(100)', 'nullable': False}, {'name': 'created_at', 'type': 'DATETIME', 'default': 'GETDATE()', 'nullable': False}]")
            cols_raw = input("Columns JSON-like: ")
            columns = eval(cols_raw)
            table_creator.create_table(table_name, columns, schema_name)
            print("Table created.")

        elif choice == '6':
            break

        else:
            print("Invalid choice. Please try again.")

    # Close the database connection
    db_connection.close()

if __name__ == "__main__":
    main()