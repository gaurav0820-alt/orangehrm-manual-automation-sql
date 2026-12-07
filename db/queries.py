"""SQL used for backend validation (OrangeHRM 5.x schema, MySQL/MariaDB).

The same queries are listed with explanations in db/queries.sql.
"""

EMPLOYEE_BY_EMPLOYEE_ID = """
    SELECT emp_number, employee_id, emp_firstname, emp_lastname
    FROM hs_hr_employee
    WHERE employee_id = %s
"""

USER_ROLE_BY_USERNAME = """
    SELECT u.user_name, r.display_name AS role_name, e.emp_firstname, e.emp_lastname
    FROM ohrm_user u
    JOIN ohrm_user_role r ON r.id = u.user_role_id
    LEFT JOIN hs_hr_employee e ON e.emp_number = u.emp_number
    WHERE u.user_name = %s AND u.deleted = 0
"""

CURRENT_EMPLOYEE_COUNT = """
    SELECT COUNT(*) AS total
    FROM hs_hr_employee
    WHERE termination_id IS NULL
      AND purged_at IS NULL
"""

ACTIVE_LEAVE_TYPES = """
    SELECT name
    FROM ohrm_leave_type
    WHERE deleted = 0
    ORDER BY name
"""

DUPLICATE_EMPLOYEE_IDS = """
    SELECT employee_id, COUNT(*) AS occurrences
    FROM hs_hr_employee
    WHERE employee_id IS NOT NULL AND employee_id <> ''
    GROUP BY employee_id
    HAVING COUNT(*) > 1
"""

USERS_WITHOUT_EMPLOYEE = """
    SELECT u.id, u.user_name
    FROM ohrm_user u
    LEFT JOIN hs_hr_employee e ON e.emp_number = u.emp_number
    WHERE u.deleted = 0 AND e.emp_number IS NULL
"""

LEAVE_REQUESTS_WITH_UNKNOWN_EMPLOYEE = """
    SELECT COUNT(*) AS orphan_requests
    FROM ohrm_leave_request
    WHERE emp_number NOT IN (SELECT emp_number FROM hs_hr_employee)
"""
