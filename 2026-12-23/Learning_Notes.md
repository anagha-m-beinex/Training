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

## Summary

Practised aggregate functions, grouped data analysis, relational constraints, SQL joins and basic subqueries. These concepts are essential for retrieving, combining and analysing data from relational databases.