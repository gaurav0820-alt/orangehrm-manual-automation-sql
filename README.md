# OrangeHRM – Manual + Automation Testing with SQL Validation

![Manual Testing](https://img.shields.io/badge/Manual%20Testing-132%20test%20cases-1F3A5F)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)
![PyTest](https://img.shields.io/badge/PyTest-8-0A9EDC?logo=pytest&logoColor=white)
![MySQL](https://img.shields.io/badge/MariaDB%20%2F%20MySQL-SQL%20checks-4479A1?logo=mysql&logoColor=white)

End-to-end QA project for **OrangeHRM 5.x**, an open-source HR management system.
It shows the full testing life cycle: **test plan → test case design → RTM → execution and defect reporting → Selenium automation → SQL backend validation**.

📑 **Project slides:** [docs/Project_Slides.pdf](docs/Project_Slides.pdf)

---

## What is inside

| Part | Files | Details |
|---|---|---|
| **Test plan** | [`manual-testing/Test_Plan.md`](manual-testing/Test_Plan.md) | scope, approach, test types, entry/exit criteria, severity, cycles, risks |
| **Test cases** | [`manual-testing/OrangeHRM_Test_Cases.xlsx`](manual-testing/OrangeHRM_Test_Cases.xlsx) | **132 test cases** with steps, test data, expected result, priority, type, technique; status drop-down and a live summary sheet |
| **RTM** | [`manual-testing/RTM.xlsx`](manual-testing/RTM.xlsx) | 14 requirements mapped to test case IDs |
| **Bug reporting** | [`manual-testing/Bug_Report_Template.md`](manual-testing/Bug_Report_Template.md) | JIRA bug fields, severity vs priority, defect life cycle |
| **Automation** | `pages/`, `tests/` | **36 PyTest tests** with Selenium and the Page Object Model |
| **SQL validation** | `db/queries.sql`, `tests/test_db_validation.py` | 7 checks: UI vs database + data-integrity queries |
| **Local setup** | `docker-compose.yml` | OrangeHRM + MariaDB for database testing |

## Manual testing

Modules covered: Login, Dashboard, Admin (users), PIM (add, search, edit/delete employees), Leave, My Info and Database.
Test design techniques: **Equivalence Partitioning, Boundary Value Analysis, State Transition** (leave status) and **Error Guessing** (security inputs).

![Test cases by module](docs/charts/manual_cases_by_module.png)

| | |
|---|---|
| ![Test cases by type](docs/charts/cases_by_type.png) | ![Test design techniques](docs/charts/cases_by_technique.png) |

Example rows from the workbook:

| TC ID | Scenario | Test data | Expected result | Technique |
|---|---|---|---|---|
| TC_LGN_02 | Invalid password | Admin / wrong123 | "Invalid credentials" alert, stays on login page | ECP |
| TC_ADM_09 | Username shorter than 5 | abcd | "Should be at least 5 characters" | BVA |
| TC_PIM_07 | First name 31 characters | 31 × 'a' | "Should not exceed 30 characters" | BVA |
| TC_LV_12 | Approve leave | pending request | status changes to Scheduled | State Transition |

> The *Status* column starts as **Not Executed**. Update it to Pass / Fail / Blocked during each test cycle; the Summary sheet recalculates automatically.

## Automation framework

```mermaid
flowchart TB
    T["Tests<br/>login · dashboard · admin · pim · leave · db"] --> P["Page Objects<br/>pages/*.py"]
    P --> B["BasePage<br/>loader waits · label locators · toasts"]
    B --> W["Selenium WebDriver"] --> APP["OrangeHRM web app"]
    T --> DB["DBClient (PyMySQL)"] --> M[("MariaDB / MySQL")]
    APP --- M
```

![Automated tests by feature](docs/charts/automated_by_feature.png)

* **Login** – valid login, 4 invalid logins from Excel (incl. SQL-injection input), required fields, logout, forgot password
* **Dashboard** – header and all 7 widgets
* **Admin** – search existing/unknown user, filter by role
* **PIM** – add → search → delete an employee end to end, last-name validation, unknown Id, table columns
* **Leave** – Leave List, My Leave, Leave Types and Entitlements screens
* **Database** – see below

## SQL validation

`tests/test_db_validation.py` compares what the UI shows with the database:

| Check | SQL used |
|---|---|
| Employee added in the UI exists with the same names | `SELECT … FROM hs_hr_employee WHERE employee_id = %s` |
| Role shown for *Admin* matches the database | 3-table `JOIN` of `ohrm_user`, `ohrm_user_role`, `hs_hr_employee` |
| "Records Found" equals current employees | `COUNT(*)` with `IS NULL` filters |
| Leave types match | `SELECT name FROM ohrm_leave_type WHERE deleted = 0` |
| No duplicate Employee Ids | `GROUP BY … HAVING COUNT(*) > 1` |
| Every user is linked to an employee | `LEFT JOIN … WHERE e.emp_number IS NULL` |
| No leave request for an unknown employee | subquery with `NOT IN` |

All queries with comments: [`db/queries.sql`](db/queries.sql). Written for the OrangeHRM 5.x schema; if your version differs, check the table and column names first.

## How to run

```bash
git clone https://github.com/gaurav0820-alt/orangehrm-manual-automation-sql.git
cd orangehrm-manual-automation-sql
python -m venv venv
venv\Scripts\activate          # Windows   (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt

pytest -m smoke                 # quick checks on the public demo
pytest -m regression            # full UI regression
pytest --browser edge --headless
```

### Database tests (local OrangeHRM)

```bash
docker compose up -d
# open http://localhost:8200 and finish the installer
#   DB host: mariadb · DB: orangehrm · user: orangehrm · password: orangehrm
```

Then in `config/config.ini` set `base_url = http://localhost:8200` and `[database] enabled = true`, and run:

```bash
pytest -m db
```

Database tests are skipped automatically when the database is not enabled.

### Reports

`reports/report.html`, Allure results in `reports/allure-results` (`allure serve reports/allure-results`), screenshots of failures in `reports/screenshots/`.

## Project structure

```
orangehrm-manual-automation-sql/
├── manual-testing/      # Test_Plan.md, OrangeHRM_Test_Cases.xlsx, RTM.xlsx, Bug_Report_Template.md
├── pages/               # base_page, login, dashboard, pim, admin, leave
├── tests/               # 36 automated tests incl. test_db_validation.py
├── db/                  # db_client.py (PyMySQL), queries.py, queries.sql
├── testdata/            # login_data.xlsx
├── utilities/           # config_reader, logger, data_readers, data_factory
├── config/config.ini
├── docker-compose.yml   # OrangeHRM + MariaDB
├── tools/generate_charts.py
└── docs/                # Project_Slides.pdf + charts
```

---

**Author:** Gaurav Bharate · [Portfolio](https://gauravbharate.netlify.app) · [GitHub](https://github.com/gaurav0820-alt)
