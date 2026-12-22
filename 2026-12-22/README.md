# PostgreSQL and SQL Fundamentals

## Morning Session – Environment Setup

### Environment Setup
- Installed and configured PostgreSQL.
- Installed DBeaver Community Edition.
- Established a connection to the local PostgreSQL server.
- Created a sample database (`training_db`) and an employee table.

### Concepts Learned

- **Database:** An organized collection of data.
- **Schema:** A logical structure used to organize database objects such as tables.
- **Table:** Stores data in rows and columns.
- **Primary Key:** Uniquely identifies each record in a table.

### PostgreSQL Data Types

| Data Type | Description |
|---|---|
| INT | Stores integer values. |
| SERIAL | Generates sequential integer values. |
| VARCHAR | Stores variable-length text. |
| DECIMAL | Stores precise numeric values. |
| DATE | Stores date values. |
| BOOLEAN | Stores TRUE or FALSE values. |

### Practical Implementation

- `01_database_setup.sql` – Database creation.
- `02_create_table.sql` – Table creation, sample data insertion and verification.

Successfully configured the database environment and verified the connection and sample data using DBeaver.

## Afternoon Session – SQL Basics

### Concepts Learned

- **CREATE TABLE:** Makes a new table with its columns and data types.
- **INSERT:** Adds new records to a table.
- **SELECT:** Reads data from a table.
- **UPDATE:** Changes existing records. Use `WHERE`, or every row changes.
- **DELETE:** Removes records. Use `WHERE`, or every row is removed.
- **WHERE:** Filters rows by a condition. Conditions can be combined with `AND`, `OR` and `NOT`.
- **ORDER BY:** Sorts results in ascending (`ASC`) or descending (`DESC`) order.
- **DISTINCT:** Removes duplicate values from the results.
- **LIMIT:** Restricts the number of rows returned.

### Practical Implementation

- `03_sql_fundamentals.sql` – Querying, filtering, sorting, updating and deleting records.