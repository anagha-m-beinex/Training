-- ========================================
-- SELECT - RETRIEVE DATA
-- ========================================

-- Retrieve all columns
SELECT * FROM employees;


-- Retrieve specific columns
SELECT name, department, salary
FROM employees;

-- ========================================
-- DISTINCT - RETRIEVE UNIQUE VALUES
-- ========================================

-- Retrieve unique departments
SELECT DISTINCT department
FROM employees;


-- ========================================
-- WHERE - FILTER RECORDS
-- ========================================

-- Employees from the IT department
SELECT * FROM employees
WHERE department = 'IT';

-- Employees earning above 45000
SELECT * FROM employees
WHERE salary > 45000;

-- Active employees
SELECT * FROM employees
WHERE is_active = TRUE;

-- ========================================
-- LOGICAL OPERATORS - AND, OR, NOT
-- ========================================

-- Employees in IT earning above 45000
SELECT * FROM employees
WHERE department = 'IT' AND salary > 45000;

-- Employees from IT or HR
SELECT * FROM employees
WHERE department = 'IT' OR department = 'HR';

-- Employees not belonging to IT
SELECT * FROM employees
WHERE NOT department = 'IT';

-- ========================================
-- ORDER BY - SORT RECORDS
-- ========================================


-- Sort employees by salary in ascending order
SELECT * FROM employees
ORDER BY salary ASC;

-- Sort employees by salary in descending order
SELECT * FROM employees
ORDER BY salary DESC;

-- Sort employees alphabetically by name
SELECT * FROM employees
ORDER BY name ASC;

-- ========================================
-- LIMIT - RESTRICT NUMBER OF RECORDS
-- ========================================


-- Retrieve the first three employees by ID
SELECT * FROM employees
ORDER BY id
LIMIT 3;

-- Retrieve the top three highest-paid employees
SELECT * FROM employees
ORDER BY salary DESC
LIMIT 3;

-- ========================================
-- UPDATE - MODIFY EXISTING RECORDS
-- ========================================

-- Update Arun's salary
UPDATE employees
SET salary = 47000
WHERE id = 1;

-- Verify the updated record
SELECT * FROM employees
WHERE id = 1;

-- ========================================
-- DELETE - REMOVE RECORDS
-- ========================================

-- Insert a temporary employee and return the generated ID
INSERT INTO employees
(name, age, department, salary, joining_date, is_active)
VALUES
('Anjali', 24, 'HR', 42000, '2025-01-10', TRUE)
RETURNING id;

-- Verify the record before deletion
SELECT * FROM employees
WHERE id = 7; -- 7 is the ID that RETURNING gave on my run;

-- Delete using the primary key
DELETE FROM employees
WHERE id = 7;


-- Verify the remaining records
SELECT * FROM employees;