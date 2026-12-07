-- =============================================================
-- OrangeHRM backend validation queries (OrangeHRM 5.x, MariaDB/MySQL)
-- Used by tests/test_db_validation.py through db/db_client.py
-- =============================================================

-- 1. Employee created from the UI is stored with the same names
SELECT emp_number, employee_id, emp_firstname, emp_lastname
FROM hs_hr_employee
WHERE employee_id = 'QA12345678';

-- 2. User role shown in Admin > Users matches the database (JOIN across 3 tables)
SELECT u.user_name, r.display_name AS role_name, e.emp_firstname, e.emp_lastname
FROM ohrm_user u
JOIN ohrm_user_role r ON r.id = u.user_role_id
LEFT JOIN hs_hr_employee e ON e.emp_number = u.emp_number
WHERE u.user_name = 'Admin' AND u.deleted = 0;

-- 3. "Records Found" on the Employee List equals current employees in the table
SELECT COUNT(*) AS total
FROM hs_hr_employee
WHERE termination_id IS NULL
  AND purged_at IS NULL;

-- 4. Leave types shown in Leave > Configure > Leave Types
SELECT name
FROM ohrm_leave_type
WHERE deleted = 0
ORDER BY name;

-- 5. Data integrity: no duplicate Employee Ids (GROUP BY + HAVING)
SELECT employee_id, COUNT(*) AS occurrences
FROM hs_hr_employee
WHERE employee_id IS NOT NULL AND employee_id <> ''
GROUP BY employee_id
HAVING COUNT(*) > 1;

-- 6. Data integrity: every login user points to an existing employee (LEFT JOIN ... IS NULL)
SELECT u.id, u.user_name
FROM ohrm_user u
LEFT JOIN hs_hr_employee e ON e.emp_number = u.emp_number
WHERE u.deleted = 0 AND e.emp_number IS NULL;

-- 7. Data integrity: no leave request for an unknown employee (subquery)
SELECT COUNT(*) AS orphan_requests
FROM ohrm_leave_request
WHERE emp_number NOT IN (SELECT emp_number FROM hs_hr_employee);

-- Extra: employees per employment status (useful for report checks)
SELECT COALESCE(s.name, 'Not set') AS employment_status, COUNT(*) AS employees
FROM hs_hr_employee e
LEFT JOIN ohrm_employment_status s ON s.id = e.emp_status
WHERE e.termination_id IS NULL
GROUP BY s.name
ORDER BY employees DESC;
