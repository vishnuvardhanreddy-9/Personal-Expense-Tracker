
# Application Testing

## Testing Overview

The Personal Expense Tracker was tested manually through
the web interface and Python terminal commands.

Testing focused on expense management, financial calculations,
input validation, filtering, budget management and data persistence.

## Testing Environment

- Operating System: macOS
- Browser: Safari
- Backend: Python and Flask
- Database: SQLite
- Testing Method: Manual testing and backend validation

## Test Results

| ID | Test Scenario | Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC01 | Empty dashboard | Open application without expenses | Zero spending and zero expenses | Zero spending and zero expenses displayed | Pass |
| TC02 | Set monthly budget | Enter 5000 | Budget and remaining balance should be Rs. 5000 | Budget and remaining balance displayed as Rs. 5000 | Pass |
| TC03 | Add expenses | Add the five sample expenses | Total spending Rs. 3300 and expense count 5 | Total spending Rs. 3300 and expense count 5 | Pass |
| TC04 | Category-wise summary | View sample expense summary | Food 1450, Travel 800, Bills 700, Entertainment 350 | All category totals displayed correctly | Pass |
| TC05 | Highest spending category | View expense summary | Food | Food displayed | Pass |
| TC06 | Category filtering | Select Food | Display Lunch and Groceries | Both matching expenses displayed | Pass |
| TC07 | Zero amount validation | Enter amount 0 | Reject the expense | Browser prevented submission | Pass |
| TC08 | Backend amount validation | Validate amount 0 using Python | Raise ValueError | Amount must be greater than zero | Pass |
| TC09 | Backend title validation | Enter a title containing only spaces | Raise ValueError | Expense title cannot be empty | Pass |
| TC10 | Backend date validation | Enter 2026-02-30 | Raise ValueError | Please enter a valid date | Pass |

## Problem-Solving Challenge

The following expected results are based on the sample
expenses provided in the assignment. The scenarios are
performed sequentially.

| Scenario | Total Spending | Remaining Budget | Expense Count |
|---|---:|---:|---:|
| Initial expenses | Rs. 3300 | Rs. 1700 | 5 |
| Update Lunch from 250 to 300 | Rs. 3350 | Rs. 1650 | 5 |
| Delete Movie expense | Rs. 3000 | Rs. 2000 | 4 |
| Add an expense of 3000 | Rs. 6000 | -Rs. 1000 | 5 |

## Additional Verification

| Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|
| Search by title | Matching expenses displayed | To confirm | Pending |
| Date-range filtering | Three expenses between December 26 and 28 | To confirm after correcting test data | Pending |
| Edit expense | Existing record updated without duplication | To confirm | Pending |
| Delete expense | Record removed and summary recalculated | To confirm | Pending |
| Delete confirmation | Cancelling deletion preserves the expense | To confirm | Pending |
| Budget exceeded | Negative remaining balance and warning | To confirm | Pending |
| Decimal accuracy | 0.10 and 0.20 increase spending by exactly 0.30 | To confirm | Pending |
| Budget reduction | Remaining budget recalculated without changing expenses | To confirm | Pending |
| Database persistence | Expenses and budget retained after restart | To confirm | Pending |
| Mobile responsiveness | Interface adapts to smaller screen sizes | To confirm | Pending |

## Testing Observations

During date-range testing, the Bus Pass expense was initially
recorded with an incorrect date. Inspecting the stored records
helped identify the incorrect test input rather than an issue
with the filtering logic.

Monetary values are stored as integer paise to avoid
floating-point precision errors.

Both frontend and backend validations are implemented to
prevent invalid expense information from being accepted.

## Testing Evidence

Screenshots demonstrating application functionality and
validation are available in the screenshots directory.


## Additional Authentication and Security Testing

Authentication was implemented as an additional feature
after completing the core assessment requirements.

| Test Case | Expected Result | Status |
|---|---|---|
| User registration | New account created successfully | Pass |
| Valid login | User redirected to personal dashboard | Pass |
| Logout | Session cleared and user redirected to login | Pass |
| Unauthorized dashboard access | Redirected to login page | Pass |
| Cross-account expense editing | Unauthorized modification prevented | Pass |
| Cross-account expense deletion | Unauthorized deletion prevented | Pass |
| Missing CSRF token | Request rejected with HTTP 400 | Pass |

Backend security tests were performed using the Flask test
client and a temporary SQLite database to avoid modifying
existing application data.

The existing screenshots document the core expense tracker
functionalities before authentication was introduced.
