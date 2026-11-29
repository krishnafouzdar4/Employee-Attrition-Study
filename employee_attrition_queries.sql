

USE employeeattrition;

SELECT COUNT(*) AS TotalEmployees
FROM employees;

SELECT *
FROM employees
LIMIT 10;

SELECT
    Attrition,
    COUNT(*) AS EmployeeCount
FROM employees
GROUP BY Attrition;