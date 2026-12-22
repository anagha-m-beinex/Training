SELECT current_database();

-- Create an employee table
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    department VARCHAR(50),
    salary DECIMAL(10, 2),
    joining_date DATE,
    is_active BOOLEAN
);

-- Insert sample employee records
INSERT INTO employees
(name, age, department, salary, joining_date, is_active)
VALUES
('Arun', 25, 'IT', 45000, '2024-01-15', TRUE),
('Meera', 28, 'HR', 40000, '2023-06-10', TRUE),
('Rahul', 30, 'Finance', 55000, '2022-03-20', TRUE),
('Priya', 26, 'IT', 48000, '2024-02-12', TRUE),
('Vishnu', 32, 'Sales', 50000, '2021-09-05', FALSE);


-- Display all employee records
SELECT * FROM employees;