# Test Plan – OrangeHRM (Open Source HR System)

| Item | Details |
|---|---|
| Application | OrangeHRM Open Source 5.x (web) |
| Test environment | Public demo `opensource-demo.orangehrmlive.com` (UI) and local Docker install with MariaDB (UI + database) |
| Prepared by | Gaurav Bharate |
| Document version | 1.0 |

## 1. Objective
Verify that the core HR workflows (login, dashboard, user management, employee management, leave and My Info) work as expected, that wrong input is handled with clear messages, and that what the UI shows matches what is stored in the database.

## 2. Scope

**In scope**

| Module | What is tested |
|---|---|
| Login | Valid/invalid login, required fields, logout, session protection, forgot password |
| Dashboard | Widgets, header, quick launch, side menu |
| Admin – Users | Search and filters, add/edit/delete user, username and password rules |
| PIM | Add employee (mandatory fields, length limits, photo upload), search and filters, edit and delete |
| Leave | Leave list and filters, apply/assign/approve/reject/cancel, leave types, entitlements |
| My Info | Personal details, contact details, qualifications |
| Database | UI vs database checks and data-integrity queries |

**Out of scope:** Performance and load testing, mobile app, third-party integrations (LDAP, OAuth), Recruitment, Performance, Time and Claim modules.

## 3. Approach

| Activity | How |
|---|---|
| Requirement analysis | Requirements written as REQ-01 … REQ-14 and traced to test cases in `RTM.xlsx` |
| Test design | Equivalence Partitioning, Boundary Value Analysis, State Transition (leave status), Error Guessing (security inputs) |
| Manual execution | 132 test cases in `OrangeHRM_Test_Cases.xlsx`; status updated per cycle |
| Automation | 41 high-value, repeatable cases automated with Python + Selenium + PyTest (Page Object Model) |
| Database validation | SQL queries on MariaDB/MySQL with JOINs, GROUP BY/HAVING and subqueries |
| Defect management | Defects logged in JIRA using `Bug_Report_Template.md` |

## 4. Test types
Smoke, Functional, Negative, Boundary, UI, Security (basic input checks), Regression, Database.

## 5. Entry criteria
- Build deployed and reachable; admin login works (smoke test passes)
- Test data available (admin user, at least one employee, leave types configured)
- Test cases reviewed

## 6. Exit criteria
- 100% of planned test cases executed
- All Critical and High defects fixed and retested
- No open defect blocking a core workflow
- Test Summary Report shared

## 7. Suspension and resumption
Testing is suspended if login fails or the build is unstable (more than 30% of smoke tests fail). It resumes once a fixed build passes smoke testing.

## 8. Defect severity

| Severity | Meaning | Example |
|---|---|---|
| Critical | Core flow blocked, no workaround | Admin cannot log in |
| High | Major function wrong | Employee saved without last name |
| Medium | Function works with a workaround | Search filter ignores Sub Unit |
| Low | Cosmetic or text issue | Misaligned label |

## 9. Test cycles

| Cycle | Content |
|---|---|
| Cycle 1 | Smoke + full functional (manual) |
| Cycle 2 | Retest fixed defects + automated regression |
| Final | Automated regression + database checks before sign-off |

## 10. Deliverables
Test Plan, Test Cases with status, RTM, defect reports, automation scripts with Allure/HTML reports, Test Summary Report.

## 11. Risks and mitigation

| Risk | Mitigation |
|---|---|
| Public demo data is reset or changed by other users | Tests create their own data and clean it up; DB tests run on a local install |
| Slow demo server causes timeouts | Explicit waits and loader checks in the framework |
| UI changes break locators | Page Object Model keeps locators in one place |
