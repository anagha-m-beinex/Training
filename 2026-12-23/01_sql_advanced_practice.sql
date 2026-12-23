-- Database: training_db
-- Prerequisite: Existing employees table from previous session.
-- ==========================================
-- 1. AGGREGATE FUNCTIONS
-- ==========================================
-- Verify existing employee records
SELECT * FROM employees
ORDER BY id;


-- COUNT - Total number of employees
SELECT COUNT(*) AS total_employees
FROM employees;


-- SUM - Total salary of employees
SELECT SUM(salary) AS total_salary
FROM employees;

-- AVG - Average employee salary
SELECT AVG(salary) AS average_salary
FROM employees;

-- MIN - Lowest employee salary
SELECT MIN(salary) AS minimum_salary
FROM employees;

-- MAX - Highest employee salary
SELECT MAX(salary) AS maximum_salary
FROM employees;

-- Combined aggregate functions
SELECT
    COUNT(*) AS total_employees,
    SUM(salary) AS total_salary,
    AVG(salary) AS average_salary,
    MIN(salary) AS minimum_salary,
    MAX(salary) AS maximum_salary
FROM employees;

-- ==========================================
-- 2. GROUP BY AND HAVING
-- ==========================================

-- GROUP BY - Number of employees in each department
SELECT department, COUNT(*) AS employee_count
FROM employees
GROUP BY department;

-- Average salary of each department
SELECT department,
       AVG(salary) AS average_salary
FROM employees
GROUP BY department;

-- HAVING - Departments with more than one employee
SELECT department, COUNT(*) AS employee_count
FROM employees
GROUP BY department
HAVING COUNT(*) > 1;

-- Departments with an average salary above 45000
SELECT department,
       AVG(salary) AS average_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 45000;

-- ==========================================
-- 3. PRIMARY KEYS AND FOREIGN KEYS
-- ==========================================

-- Create departments table with a primary key
CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50) NOT NULL
);

-- Insert department records
INSERT INTO departments VALUES
(1, 'IT'),
(2, 'HR'),
(3, 'Finance'),
(4, 'Marketing');

-- View department records
SELECT * FROM departments;


-- Create employee_details table with primary and foreign keys
CREATE TABLE employee_details (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(50) NOT NULL,
    salary NUMERIC(10, 2),
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

-- Insert employee records
INSERT INTO employee_details VALUES
(101, 'Anjali', 50000, 1),
(102, 'Rahul', 45000, 2),
(103, 'Arun', 60000, 1),
(104, 'Meera', 55000, 3),
(105, 'Vishnu', 40000, NULL);

-- View employee_details table
SELECT * FROM employee_details;
-- ==========================================
-- 4. SQL JOINS
-- ==========================================

-- INNER JOIN - Employees with matching departments
SELECT e.employee_id,
       e.employee_name,
       d.department_name
FROM employee_details e
INNER JOIN departments d
ON e.department_id = d.department_id;


-- LEFT JOIN - All employees, including unassigned employees
SELECT e.employee_id,
       e.employee_name,
       d.department_name
FROM employee_details e
LEFT JOIN departments d
ON e.department_id = d.department_id;

-- RIGHT JOIN - All departments, including empty departments
SELECT e.employee_id,
       e.employee_name,
       d.department_name
FROM employee_details e
RIGHT JOIN departments d
ON e.department_id = d.department_id;

-- FULL JOIN - All employees and departments
SELECT e.employee_id,
       e.employee_name,
       d.department_name
FROM employee_details e
FULL JOIN departments d
ON e.department_id = d.department_id;


-- ==========================================
-- 5. BASIC SUBQUERIES
-- ==========================================

-- Employees earning above the average salary
SELECT employee_name, salary
FROM employee_details
WHERE salary > (
    SELECT AVG(salary)
    FROM employee_details
);

-- Employee with the highest salary
SELECT employee_name, salary
FROM employee_details
WHERE salary = (
    SELECT MAX(salary)
    FROM employee_details
);

-- Employees belonging to the IT department
SELECT employee_name, salary
FROM employee_details
WHERE department_id IN (
    SELECT department_id
    FROM departments
    WHERE department_name = 'IT'
);






































