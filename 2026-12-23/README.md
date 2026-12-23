# SQL Advanced Practice and Employee Data Analysis

**Date:** 23 December 2026  
**Tools:** PostgreSQL, DBeaver, Git and GitHub

## Morning Session – Learning and Practice

Practised aggregate functions, GROUP BY and HAVING, primary and foreign keys, SQL joins and basic subqueries using the `training_db` database.

### Resources

- [SQL Practice Script](01_sql_advanced_practice.sql)
- [Learning Notes](Learning_Notes.md)

### 1. Aggregate Functions

#### Verify Employee Records

**Purpose:** Retrieve existing employee records ordered by ID.

**Approach:** I selected all columns with `SELECT *` and sorted the rows with `ORDER BY id`.

<img src="screenshots/Screenshot (566).png" alt="Verify Employee Records – DBeaver query and result" width="700">

#### COUNT()

**Purpose:** Count the total number of employees. Result: 5.

**Approach:** `COUNT(*)` counts every row in `employees`.

<img src="screenshots/Screenshot (567).png" alt="COUNT() – DBeaver query and result" width="700">

#### SUM()

**Purpose:** Calculate the total employee salary. Result: 240,000.

**Approach:** `SUM(salary)` adds up the salary column.

<img src="screenshots/Screenshot (568).png" alt="SUM() – DBeaver query and result" width="700">

#### AVG()

**Purpose:** Calculate the average employee salary. Result: 48,000.

**Approach:** `AVG(salary)` adds the salaries and divides by the number of salaries.

<img src="screenshots/Screenshot (570).png" alt="AVG() – DBeaver query and result" width="700">

#### MIN()

**Purpose:** Find the lowest salary. Result: 40,000.

**Approach:** `MIN(salary)` picks the smallest salary.

<img src="screenshots/Screenshot (571).png" alt="MIN() – DBeaver query and result" width="700">

#### MAX()

**Purpose:** Find the highest salary. Result: 55,000.

**Approach:** `MAX(salary)` picks the largest salary.

<img src="screenshots/Screenshot (572).png" alt="MAX() – DBeaver query and result" width="700">

#### Combined Aggregate Functions

**Purpose:** Generate a salary summary containing the employee count, total, average, minimum and maximum salary.

**Approach:** I put all five functions in one `SELECT`, so they come back as one row.

<img src="screenshots/Screenshot (574).png" alt="Combined Aggregate Functions – DBeaver query and result" width="700">

### 2. GROUP BY and HAVING

#### Employee Count by Department

**Purpose:** Group employees by department and count the records in each group.

**Approach:** `GROUP BY department` makes one group per department, and `COUNT(*)` counts each group.

<img src="screenshots/Screenshot (575).png" alt="Employee Count by Department – DBeaver query and result" width="700">

#### Average Salary by Department

**Purpose:** Calculate the average salary for each department.

**Approach:** I grouped by department and used `AVG(salary)` on each group.

<img src="screenshots/Screenshot (576).png" alt="Average Salary by Department – DBeaver query and result" width="700">

#### Departments with More Than One Employee

**Purpose:** Use HAVING to filter departments with an employee count greater than one. IT has two employees.

**Approach:** After grouping, `HAVING COUNT(*) > 1` keeps only groups with more than one employee.

<img src="screenshots/Screenshot (577).png" alt="Departments with More Than One Employee – DBeaver query and result" width="700">

#### Departments with Average Salary Above 45,000

**Purpose:** Filter grouped results using AVG(salary). Finance, Sales and IT satisfy the condition.

**Approach:** After grouping, `HAVING AVG(salary) > 45000` keeps only groups with a higher average.

<img src="screenshots/Screenshot (578).png" alt="Departments with Average Salary Above 45,000 – DBeaver query and result" width="700">

### 3. Primary Keys and Foreign Keys

#### Departments Table

**Purpose:** Create a departments table with department_id as the primary key, insert four department records and verify the data.

**Approach:** I created the table with `department_id` as `PRIMARY KEY`, inserted four rows and selected them.

<img src="screenshots/Screenshot (582).png" alt="Departments Table – DBeaver query and result" width="700">

#### Employee Details Table

**Purpose:** Create employee_details with employee_id as the primary key and department_id as a foreign key referencing departments. Insert and retrieve five employee records, including one unassigned employee.

**Approach:** I added a `FOREIGN KEY` so that `department_id` must exist in `departments` (or be NULL).

<img src="screenshots/Screenshot (583).png" alt="Employee Details Table – DBeaver query and result" width="700">

### 4. SQL Joins

#### INNER JOIN

**Purpose:** Retrieve employees with matching departments. Returns four rows.

**Approach:** I matched both tables on `department_id`. Only matching rows are returned.

<img src="screenshots/Screenshot (584).png" alt="INNER JOIN – DBeaver query and result" width="700">

#### LEFT JOIN

**Purpose:** Retrieve all employees, including Vishnu, whose department is NULL. Returns five rows.

**Approach:** `employee_details` is the left table, so every employee is kept.

<img src="screenshots/Screenshot (586).png" alt="LEFT JOIN – DBeaver query and result" width="700">

#### RIGHT JOIN

**Purpose:** Retrieve all departments, including Marketing, which has no assigned employees. Returns five rows.

**Approach:** `departments` is the right table, so every department is kept.

<img src="screenshots/Screenshot (587).png" alt="RIGHT JOIN – DBeaver query and result" width="700">

#### FULL JOIN

**Purpose:** Retrieve matching and unmatched records from both tables, including Vishnu and Marketing. Returns six rows.

**Approach:** `FULL JOIN` keeps unmatched rows from both sides.

<img src="screenshots/Screenshot (588).png" alt="FULL JOIN – DBeaver query and result" width="700">

### 5. Basic Subqueries

#### Employees Earning Above Average Salary

**Purpose:** Use AVG() in a subquery to filter employees earning above the average salary in employee_details. Returns Arun and Meera.

**Approach:** The inner query finds the average salary, and the outer query keeps salaries above it.

<img src="screenshots/Screenshot (589).png" alt="Employees Earning Above Average Salary – DBeaver query and result" width="700">

#### Highest-Paid Employee

**Purpose:** Use MAX() in a subquery to identify the highest-paid employee in employee_details. Arun earns 60,000.

**Approach:** The inner query finds the top salary, and the outer query finds who earns it.

<img src="screenshots/Screenshot (590).png" alt="Highest-Paid Employee – DBeaver query and result" width="700">

#### Employees in the IT Department

**Purpose:** Use an IN subquery to retrieve employees assigned to IT. Returns Anjali and Arun.

**Approach:** The inner query finds the IT department's ID, and the outer query uses `IN` to find its employees.

<img src="screenshots/Screenshot (591).png" alt="Employees in the IT Department – DBeaver query and result" width="700">

## Afternoon Session – Employee Data Analysis

- [Employee Analysis Script](02_employees_analysis.sql)
- Dataset: [Neon Employees sample database](https://github.com/neondatabase/postgres-sample-dbs#employees-database)

### Setup and Verification

#### Create the Database

**Purpose:** Keep the sample data separate from `training_db`.

**Approach:** I ran `CREATE DATABASE employees`.

<img src="screenshots/Screenshot (595).png" alt="Create the Database" width="700">

#### Import the Dataset

**Purpose:** Load the tables and data.

**Approach:** I used the PostgreSQL restore option (`pg_restore`) in DBeaver.

<img src="screenshots/Screenshot (599).png" alt="Import the Dataset" width="700">

#### Imported Tables

**Purpose:** Confirm the import created the tables.

**Approach:** I expanded the `employees` schema in DBeaver.

<img src="screenshots/Screenshot (600).png" alt="Imported Tables" width="700">

#### Active Database

**Purpose:** Make sure I was querying the right database.

**Approach:** I ran `SELECT current_database()`.

**Result:** `employees`

<img src="screenshots/Screenshot (601).png" alt="Active Database" width="700">

#### Total Employees

**Purpose:** Check the employee records.

**Approach:** I used `COUNT(*)` on `employees.employee`.

**Result:** 300,024

<img src="screenshots/Screenshot (602).png" alt="Total Employees" width="700">

#### Total Departments

**Purpose:** Check the department records.

**Approach:** I used `COUNT(*)` on `employees.department`.

**Result:** 9

<img src="screenshots/Screenshot (603).png" alt="Total Departments" width="700">

### Database Structure

| Table | What it stores |
|---|---|
| employee | Personal and hiring details |
| department | Department ID and name |
| department_employee | Which department an employee belongs to, with dates |
| department_manager | Department managers, with dates |
| salary | Salary history |
| title | Job title history |

`salary`, `title`, `department_employee` and `department_manager` link to `employee` by `employee_id`. The last two also link to `department` by `department_id`.

#### ER Diagram

**Purpose:** Understand the table relationships.

**Approach:** I opened the diagram view of the schema in DBeaver.

<img src="screenshots/Screenshot (605).png" alt="ER Diagram" width="700">

#### Employee Table

**Purpose:** See the employee columns.

**Approach:** I used `LIMIT 5` to view only five rows.

<img src="screenshots/Screenshot (606).png" alt="Employee Table" width="700">

#### Department Table

**Purpose:** See the departments.

**Approach:** I selected all rows.

<img src="screenshots/Screenshot (607).png" alt="Department Table" width="700">

#### Department Assignments

**Purpose:** See how employees link to departments.

**Approach:** I viewed five rows of `department_employee`.

<img src="screenshots/Screenshot (608).png" alt="Department Assignments" width="700">

#### Latest Records

**Purpose:** Find how current records are marked.

**Approach:** I used two subqueries with `MAX(to_date)`.

**Result:** Both are `9999-01-01`, which marks a current record. All six tasks filter on it.

<img src="screenshots/Screenshot (609).png" alt="Latest Records" width="700">

### Assignment Tasks

#### Task 1: Employees with Department Names

**Purpose:** Show each current employee with their department.

**Approach:** I joined `employee` to `department_employee`, then to `department`, and kept rows where `to_date` is `9999-01-01`.

<img src="screenshots/Screenshot (610).png" alt="Task 1: Employees with Department Names" width="700">

#### Task 2: Average Salary per Department

**Purpose:** Compare salaries across departments.

**Approach:** I joined `department`, `department_employee` and `salary`, kept current rows, grouped by department, and used `AVG` rounded to 2 decimals.

**Result:** Sales has the highest average (88,852.97) and Human Resources the lowest (63,921.90).

<img src="screenshots/Screenshot (611).png" alt="Task 2: Average Salary per Department" width="700">

#### Task 3: Highest-Paid Employee per Department

**Purpose:** Find the top earner in each department.

**Approach:** I sorted by department and then salary from high to low. `DISTINCT ON (d.dept_name)` keeps the first row of each department. If two people tie, `e.id` picks the one with the smaller ID.

**Result:** Nine rows. The highest of them is Tokuyasu Pesch in Sales (158,220).

<img src="screenshots/Screenshot (613).png" alt="Task 3: Highest-Paid Employee per Department" width="700">

#### Task 4: Employee Count per Department

**Purpose:** Find the size of each department.

**Approach:** I kept current assignments, grouped by department and used `COUNT`.

**Result:** Development is the largest (61,386) and Finance the smallest (12,437). The counts total 240,124, fewer than the 300,024 employee records, because only current assignments are counted.

<img src="screenshots/Screenshot (614).png" alt="Task 4: Employee Count per Department" width="700">

#### Task 5: Departments with More Than Five Employees

**Purpose:** Filter departments by size.

**Approach:** I reused Task 4 and added `HAVING COUNT(de.employee_id) > 5`.

**Result:** All nine departments qualify.

<img src="screenshots/Screenshot (615).png" alt="Task 5: Departments with More Than Five Employees" width="700">

#### Task 6: Employees Earning Above Average

**Purpose:** Find employees paid more than the current average.

**Approach:** The subquery calculates the average of current salaries. The outer query joins `employee` with `salary` and keeps current salaries above that average.

<img src="screenshots/Screenshot (616).png" alt="Task 6: Employees Earning Above Average" width="700">