-- ============================================
-- EMPLOYEE DATA ANALYSIS
-- Database: employees
-- Schema: employees
-- ============================================

-- ============================================
-- 1. DATABASE VERIFICATION
-- ============================================

-- Verify the active database
SELECT current_database();

-- Verify the total number of employees
SELECT COUNT(*) AS total_employees
FROM employees.employee;

-- Verify the total number of departments
SELECT COUNT(*) AS total_departments
FROM employees.department;

-- ============================================
-- 2. DATABASE STRUCTURE AND TABLE EXPLORATION
-- ============================================

-- Database structure and relationships reviewed using the ER diagram in DBeaver.

-- Explore employee details
SELECT * FROM employees.employee
LIMIT 5;

-- Explore department details
SELECT * FROM employees.department;

-- Explore employee-department assignments
SELECT * FROM employees.department_employee
LIMIT 5;

-- Identify the latest department and salary end dates
SELECT
    (SELECT MAX(to_date) FROM employees.department_employee)
        AS latest_department_date,
    (SELECT MAX(to_date) FROM employees.salary)
        AS latest_salary_date;



-- ============================================
-- 3. PRACTICAL ASSIGNMENT
-- ============================================

-- Task 1: Retrieve employee details along with their department names.
SELECT e.*, d.dept_name
FROM employees.employee AS e
INNER JOIN employees.department_employee AS de
ON e.id = de.employee_id
INNER JOIN employees.department AS d
ON de.department_id = d.id
WHERE de.to_date = '9999-01-01';


-- Task 2: Average salary for each department
SELECT d.dept_name, ROUND(AVG(s.amount), 2) AS avg_salary
FROM employees.department AS d
INNER JOIN employees.department_employee AS de
ON d.id = de.department_id
INNER JOIN employees.salary AS s
ON de.employee_id = s.employee_id
WHERE de.to_date = '9999-01-01'
AND s.to_date = '9999-01-01'
GROUP BY d.dept_name;

-- Task 3: Highest-paid employee in each department
SELECT DISTINCT ON (d.dept_name)
    d.dept_name, e.first_name, e.last_name, s.amount
FROM employees.employee AS e
INNER JOIN employees.department_employee AS de
ON e.id = de.employee_id
INNER JOIN employees.department AS d
ON de.department_id = d.id
INNER JOIN employees.salary AS s
ON e.id = s.employee_id
WHERE de.to_date = '9999-01-01'
AND s.to_date = '9999-01-01'
ORDER BY d.dept_name, s.amount DESC, e.id;

-- Task 4: Employee count in each department
SELECT d.dept_name, COUNT(de.employee_id) AS employee_count
FROM employees.department AS d
INNER JOIN employees.department_employee AS de
ON d.id = de.department_id
WHERE de.to_date = '9999-01-01'
GROUP BY d.dept_name;


-- Task 5: Departments with more than five employees
SELECT d.dept_name, COUNT(de.employee_id) AS employee_count
FROM employees.department AS d
INNER JOIN employees.department_employee AS de
ON d.id = de.department_id
WHERE de.to_date = '9999-01-01'
GROUP BY d.dept_name
HAVING COUNT(de.employee_id) > 5;

-- Task 6: Employees earning above the average salary
SELECT e.id, e.first_name, e.last_name, s.amount
FROM employees.employee AS e
INNER JOIN employees.salary AS s
ON e.id = s.employee_id
WHERE s.to_date = '9999-01-01'
AND s.amount > (
    SELECT AVG(amount)
    FROM employees.salary
    WHERE to_date = '9999-01-01'
);