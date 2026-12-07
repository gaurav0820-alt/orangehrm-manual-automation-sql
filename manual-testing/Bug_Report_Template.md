# Bug Report Template (used for JIRA tickets)

| Field | Value |
|---|---|
| Bug ID | BUG-<module>-<number> (e.g. BUG-PIM-001) |
| Summary | One line: what is wrong and where |
| Module | Login / Dashboard / Admin / PIM / Leave / My Info |
| Linked test case | TC_xxx_nn |
| Environment | Browser + version, OS, build/version, URL |
| Severity | Critical / High / Medium / Low |
| Priority | P1 / P2 / P3 / P4 |
| Status | New → Assigned → In Progress → Fixed → Retest → Closed (or Reopened) |
| Reported by / date | |

**Pre-conditions**
What must be true before starting (user role, data that must exist).

**Steps to reproduce**
1. …
2. …
3. …

**Test data**
Exact values used.

**Expected result**
What should happen according to the requirement.

**Actual result**
What actually happens (exact error text).

**Attachments**
Screenshot, screen recording, browser console log.

---

### Example (format only)

| Field | Value |
|---|---|
| Summary | PIM – Employee saved when last name contains only spaces |
| Module | PIM – Add Employee |
| Linked test case | TC_PIM_04 |
| Environment | Chrome 131, Windows 11, OrangeHRM 5.x |
| Severity / Priority | Medium / P2 |

Steps: 1. Open PIM > Add Employee 2. First name = "Rahul" 3. Last name = three spaces 4. Click Save
Expected: "Required" is shown under Last Name.
Actual: *(fill in what you observe)*

### Defect life cycle
`New → Assigned → Open → Fixed → Retest → Verified → Closed`, with `Reopened` when retest fails and `Rejected / Duplicate / Deferred` as triage outcomes.
