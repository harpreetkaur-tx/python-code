# Python SQL Service

This project provides a generic Python service for connecting to a SQL Server database and performing various database operations such as fetching the schema, inserting, updating, and deleting records.

## Project Structure

```
python-sqlservice
├── src
│   ├── main.py          # Entry point of the application
│   ├── db
│   │   ├── connection.py # Manages database connection
│   │   ├── operations.py  # Provides CRUD operations
│   │   └── schema.py      # Fetches database schema
│   └── config
│       └── settings.py    # Configuration settings
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd python-sqlservice
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Configure the database connection settings in `src/config/settings.py`.

## Usage

To run the application, execute the following command:
```
python src/main.py
```

## Features

- Connect to a SQL Server database.
- Fetch the database schema based on provided parameters.
- Perform CRUD operations:
  - Insert records into the database.
  - Update existing records.
  - Delete records from the database.

## License

This project is licensed under the MIT License.