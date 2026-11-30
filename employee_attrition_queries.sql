
USE employeeattrition;

SELECT COUNT(*) AS TotalEmployees FROM employees;

SELECT * FROM employees LIMIT 10;

SELECT Attrition, COUNT(*) AS EmployeeCount
FROM employees
GROUP BY Attrition;

SELECT Department, COUNT(*) AS TotalEmployees, SUM(Attrition = 'Yes') AS EmployeesLeft, ROUND( SUM(Attrition = 'Yes') * 100.0 / COUNT(*), 2 ) AS AttritionRate
FROM employees
GROUP BY Department
ORDER BY AttritionRate DESC;

SELECT e.EmployeeNumber, e.Department, e.JobRole, e.MonthlyIncome
FROM employees e
WHERE e.MonthlyIncome > ( SELECT AVG(e2.MonthlyIncome) FROM employees e2 WHERE e2.Department = e.Department )
ORDER BY e.Department, e.MonthlyIncome DESC;

SELECT EmployeeNumber, JobRole, YearsAtCompany, RANK() OVER ( PARTITION BY JobRole ORDER BY YearsAtCompany DESC ) AS TenureRank
FROM employees;

SELECT IncomeBand, COUNT(*) AS TotalEmployees, SUM(Attrition = 'Yes') AS EmployeesLeft, ROUND(SUM(Attrition = 'Yes') * 100.0 / COUNT(*), 2 ) AS AttritionRate
FROM employees
GROUP BY IncomeBand
ORDER BY AttritionRate DESC;

SELECT JobRole, COUNT(*) AS TotalEmployees, ROUND(AVG(MonthlyIncome), 2) AS AverageIncome, SUM(Attrition = 'Yes') AS EmployeesLeft
FROM employees
GROUP BY JobRole
ORDER BY AverageIncome DESC;
