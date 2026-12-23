# SQL Learning Notes

**Date:** 23 December 2026

**Database:** PostgreSQL

**Tool:** DBeaver

## 1. Aggregate Functions

Aggregate functions summarize multiple records into a single result.

| Function | Purpose |
|---|---|
| COUNT() | Counts records. |
| SUM() | Calculates the total of numeric values. |
| AVG() | Calculates the average value. |
| MIN() | Returns the minimum value. |
| MAX() | Returns the maximum value. |

**Key learning:** COUNT(*) counts all rows, whereas COUNT(column) counts non-NULL values. SUM, AVG, MIN and MAX ignore NULL values.

## 2. GROUP BY and HAVING

- GROUP BY groups records with common values and is commonly used with aggregate functions.
- HAVING filters grouped results based on specified conditions.
- WHERE filters individual records before grouping, while HAVING filters results after grouping.

These clauses are useful for department-wise analysis and generating summarized reports.

## 3. Primary Keys and Foreign Keys

**Primary Key:** Uniquely identifies each record in a table. It cannot contain duplicate or NULL values.

**Foreign Key:** Establishes a relationship between tables by referencing a primary key or another unique key in a related table.

A foreign key can contain duplicate values and may contain NULL values unless restricted.

These constraints help maintain data integrity and relationships between tables.

## 4. SQL Joins

Joins retrieve related information from multiple tables.

| Join | Description |
|---|---|
| INNER JOIN | Returns matching records from both tables. |
| LEFT JOIN | Returns all records from the left table and matching records from the right table. |
| RIGHT JOIN | Returns all records from the right table and matching records from the left table. |
| FULL JOIN | Returns matching and unmatched records from both tables. |

Unmatched columns are represented by NULL values in outer joins.

## 5. Basic Subqueries

A subquery is a SQL query nested within another query. Its result is used by the outer query to retrieve or filter records.

Subqueries can be used with operators such as IN, =, > and <.

Examples include identifying employees earning above the average salary, finding the highest-paid employee and retrieving employees belonging to a specific department.

## 6. Understanding the Dataset

This is sample data about a company: its employees, departments, salaries and job titles. It has 300,024 employee records and 9 departments.

| Table | In simple words | Main columns |
|---|---|---|
| employee | Who the person is | id, birth_date, first_name, last_name, gender, hire_date |
| department | List of departments | id, dept_name |
| department_employee | Who works or worked in which department | employee_id, department_id, from_date, to_date |
| department_manager | Who manages or managed each department | employee_id, department_id, from_date, to_date |
| salary | What each person was paid, and when | employee_id, amount, from_date, to_date |
| title | Each person's job titles over time | employee_id, title, from_date, to_date |

## 7. Employee Data Analysis

- **Schema:** the tables are inside the `employees` schema, so I wrote names like `employees.employee`.
- **History tables:** salary and department tables keep old records too. `to_date = '9999-01-01'` picks the current ones. Without this filter, old salaries and departments get mixed in.
- **Chaining joins:** `employee` has no department column, so I went through `department_employee` to reach `department`.
- **DISTINCT ON:** a PostgreSQL feature that keeps the first row of each group. `ORDER BY` decides which row is first.
- **WHERE and HAVING:** `WHERE` picked current records before grouping, and `HAVING` filtered the department counts after grouping.
- **Subquery with the same filter:** the average in Task 6 also uses only current salaries, so both sides compare the same kind of data.

## Summary

I learned how to use aggregate functions, GROUP BY and HAVING, primary and foreign keys, SQL joins and subqueries. I applied them to the Employees sample database, where I learned what its tables hold, joined them to get department and salary details, and filtered for current records.