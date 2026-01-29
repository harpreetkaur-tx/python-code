from db.connection import DatabaseConnection
from config import settings

def fetch_table_schema(cursor, table_name, schema_name='dbo'):
    query = f"""
    SELECT 
        COLUMN_NAME,
        DATA_TYPE,
        CHARACTER_MAXIMUM_LENGTH,
        IS_NULLABLE
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_NAME = '{table_name}' AND TABLE_SCHEMA = '{schema_name}';
    """
    cursor.execute(query)
    return cursor.fetchall()

def print_schema(columns):
    print("\nTable Schema:")
    for col in columns:
        print(f"Column: {col.COLUMN_NAME}, Type: {col.DATA_TYPE}, Max Length: {col.CHARACTER_MAXIMUM_LENGTH}, Nullable: {col.IS_NULLABLE}")

def get_column_names(columns):
    return [col.COLUMN_NAME for col in columns]

def main():
    db_connection = DatabaseConnection(
        host=settings.host,
        user=settings.user,
        password=settings.password,
        database=settings.database,
        port=settings.port
    )
    cursor = db_connection.get_cursor()

    table_name = input("Enter table name: ")
    schema_name = input("Enter schema name (default 'dbo'): ") or 'dbo'

    print(f"\nFetching schema for table '{table_name}' in schema '{schema_name}'...")
    columns = fetch_table_schema(cursor, table_name, schema_name)
    if not columns:
        print("No columns found or table does not exist.")
        return

    print_schema(columns)
    col_names = get_column_names(columns)
    pk_col = col_names[0]  # Assuming first column is PK

    while True:
        print("\nDatabase Service")
        print("1. Insert")
        print("2. Update")
        print("3. Delete")
        print("4. Retrieve")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            values = []
            for col in col_names:
                val = input(f"Enter value for {col}: ")
                values.append(val)
            placeholders = ', '.join(['?'] * len(values))
            query = f"INSERT INTO {table_name} ({', '.join(col_names)}) VALUES ({placeholders})"
            cursor.execute(query, values)
            cursor.connection.commit()
            print("Row inserted.")

        elif choice == '2':
            pk_val = input(f"Enter {pk_col} value to update: ")
            update_cols = [col for col in col_names if col != pk_col]
            update_vals = []
            for col in update_cols:
                val = input(f"Enter new value for {col}: ")
                update_vals.append(val)
            set_clause = ', '.join([f"{col} = ?" for col in update_cols])
            query = f"UPDATE {table_name} SET {set_clause} WHERE {pk_col} = ?"
            cursor.execute(query, update_vals + [pk_val])
            cursor.connection.commit()
            print("Row updated.")

        elif choice == '3':
            pk_val = input(f"Enter {pk_col} value to delete: ")
            query = f"DELETE FROM {table_name} WHERE {pk_col} = ?"
            cursor.execute(query, pk_val)
            cursor.connection.commit()
            print("Row deleted.")

        elif choice == '4':
            query = f"SELECT * FROM {table_name}"
            cursor.execute(query)
            rows = cursor.fetchall()
            print("Data:")
            for row in rows:
                print(tuple(row))
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")

    cursor.close()
    db_connection.disconnect()

if __name__ == "__main__":
    main()