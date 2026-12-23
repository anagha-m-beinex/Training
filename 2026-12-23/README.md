# SQL Advanced Practice and Employee Data Analysis

**Date:** 23 December 2026  
**Tools:** PostgreSQL, DBeaver, Docker, Git and GitHub

## Morning Session – Learning and Practice

Practised aggregate functions, GROUP BY and HAVING, primary and foreign keys, SQL joins and basic subqueries using the `training_db` database.

### Resources

- [SQL Practice Script](01_sql_advanced_practice.sql)
- [Learning Notes](Learning_Notes.md)

### 1. Aggregate Functions

#### Verify Employee Records

**Purpose:** Retrieve existing employee records ordered by ID.

<img src="screenshots/Screenshot (566).png" alt="Verify Employee Records – DBeaver query and result" width="700">

#### COUNT()

**Purpose:** Count the total number of employees. Result: 5.

<img src="screenshots/Screenshot (567).png" alt="COUNT() – DBeaver query and result" width="700">

#### SUM()

**Purpose:** Calculate the total employee salary. Result: 240,000.

<img src="screenshots/Screenshot (568).png" alt="SUM() – DBeaver query and result" width="700">

#### AVG()

**Purpose:** Calculate the average employee salary. Result: 48,000.

<img src="screenshots/Screenshot (570).png" alt="AVG() – DBeaver query and result" width="700">

#### MIN()

**Purpose:** Find the lowest salary. Result: 40,000.

<img src="screenshots/Screenshot (571).png" alt="MIN() – DBeaver query and result" width="700">

#### MAX()

**Purpose:** Find the highest salary. Result: 55,000.

<img src="screenshots/Screenshot (572).png" alt="MAX() – DBeaver query and result" width="700">

#### Combined Aggregate Functions

**Purpose:** Generate a salary summary containing the employee count, total, average, minimum and maximum salary.

<img src="screenshots/Screenshot (574).png" alt="Combined Aggregate Functions – DBeaver query and result" width="700">

### 2. GROUP BY and HAVING

#### Employee Count by Department

**Purpose:** Group employees by department and count the records in each group.

<img src="screenshots/Screenshot (575).png" alt="Employee Count by Department – DBeaver query and result" width="700">

#### Average Salary by Department

**Purpose:** Calculate the average salary for each department.

<img src="screenshots/Screenshot (576).png" alt="Average Salary by Department – DBeaver query and result" width="700">

#### Departments with More Than One Employee

**Purpose:** Use HAVING to filter departments with an employee count greater than one. IT has two employees.

<img src="screenshots/Screenshot (577).png" alt="Departments with More Than One Employee – DBeaver query and result" width="700">

#### Departments with Average Salary Above 45,000

**Purpose:** Filter grouped results using AVG(salary). Finance, Sales and IT satisfy the condition.

<img src="screenshots/Screenshot (578).png" alt="Departments with Average Salary Above 45,000 – DBeaver query and result" width="700">

### 3. Primary Keys and Foreign Keys

#### Departments Table

**Purpose:** Create a departments table with department_id as the primary key, insert four department records and verify the data.

<img src="screenshots/Screenshot (582).png" alt="Departments Table – DBeaver query and result" width="700">

#### Employee Details Table

**Purpose:** Create employee_details with employee_id as the primary key and department_id as a foreign key referencing departments. Insert and retrieve five employee records, including one unassigned employee.

<img src="screenshots/Screenshot (583).png" alt="Employee Details Table – DBeaver query and result" width="700">

### 4. SQL Joins

#### INNER JOIN

**Purpose:** Retrieve employees with matching departments. Returns four rows.

<img src="screenshots/Screenshot (584).png" alt="INNER JOIN – DBeaver query and result" width="700">

#### LEFT JOIN

**Purpose:** Retrieve all employees, including Vishnu, whose department is NULL. Returns five rows.

<img src="screenshots/Screenshot (586).png" alt="LEFT JOIN – DBeaver query and result" width="700">

#### RIGHT JOIN

**Purpose:** Retrieve all departments, including Marketing, which has no assigned employees. Returns five rows.

<img src="screenshots/Screenshot (587).png" alt="RIGHT JOIN – DBeaver query and result" width="700">

#### FULL JOIN

**Purpose:** Retrieve matching and unmatched records from both tables, including Vishnu and Marketing. Returns six rows.

<img src="screenshots/Screenshot (588).png" alt="FULL JOIN – DBeaver query and result" width="700">

### 5. Basic Subqueries

#### Employees Earning Above Average Salary

**Purpose:** Use AVG() in a subquery to filter employees earning above the average salary in employee_details. Returns Arun and Meera.

<img src="screenshots/Screenshot (589).png" alt="Employees Earning Above Average Salary – DBeaver query and result" width="700">

#### Highest-Paid Employee

**Purpose:** Use MAX() in a subquery to identify the highest-paid employee in employee_details. Arun earns 60,000.

<img src="screenshots/Screenshot (590).png" alt="Highest-Paid Employee – DBeaver query and result" width="700">

#### Employees in the IT Department

**Purpose:** Use an IN subquery to retrieve employees assigned to IT. Returns Anjali and Arun.

<img src="screenshots/Screenshot (591).png" alt="Employees in the IT Department – DBeaver query and result" width="700">

### Morning Session Summary

Completed all five assigned SQL topics using practical examples. The `employees` table was used for aggregate functions and grouped analysis, while `departments` and `employee_details` were used to practise relational constraints, joins and subqueries.
