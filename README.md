
# Personal Expense Tracker

## Project Overview

Personal Expense Tracker is a web application designed to help
college students manage their daily expenses and monthly budgets.

The application allows users to record, update, delete, search
and categorize expenses while monitoring their spending habits
and remaining budget.

Users can create individual accounts and securely manage their
own expenses and budgets.

## Live Application

https://vishnuvardhanreddy.pythonanywhere.com

The application is hosted on PythonAnywhere. New users can
register an account and log in to access their personal dashboard.

## Features

### Expense Management

- Add, view, edit and delete expenses.
- Delete confirmation to prevent accidental removal.
- Display expenses in reverse chronological order.
- Six predefined expense categories.
- Search expenses by title.
- Filter expenses by category and date range.
- Optional expense descriptions.

### Expense Summary

- Total spending and expense count.
- Category-wise spending summary.
- Highest spending category.
- Automatic summary updates after expense modifications.

### Monthly Budget Management

- Set and update monthly budgets.
- Display monthly spending and remaining balance.
- Overspending warnings.
- Independent budget tracking for each month.

### Authentication and Security

- User registration, login and logout.
- Password hashing using Werkzeug.
- Flask session-based authentication.
- Username and password validation.
- Protected application routes.
- Individual expenses and budgets for each user.
- CSRF protection for POST requests.
- Prevention of unauthorized cross-account access.
- HTTPS and secure session cookies in the hosted application.

### Additional Features

- Frontend and backend input validation.
- Accurate monetary calculations using integer paise.
- Persistent SQLite database storage.
- Responsive interface for desktop and mobile screens.
- Empty-state messages.

## Technologies Used

| Technology | Purpose | Reason for Selection |
|---|---|---|
| Python | Business logic | Readable and maintainable |
| Flask | Backend development | Lightweight web framework |
| SQLite | Database | Persistent storage without a separate server |
| HTML | Page structure | Simple and accessible interface |
| CSS | Styling | Responsive design |
| JavaScript | Frontend interactions | Lightweight client-side validation |
| Jinja2 | Template rendering | Dynamic HTML generation |
| Werkzeug | Password security | Password hashing and verification |
| Git and GitHub | Version control | Source code management |
| PythonAnywhere | Deployment | Online application hosting |

## Project Structure

```text
Personal-Expense-Tracker/
├── app.py
├── database.py
├── auth_service.py
├── expense_service.py
├── templates/
│   ├── index.html
│   ├── login.html
│   └── register.html
├── static/
│   ├── style.css
│   └── script.js
├── screenshots/
├── requirements.txt
├── TESTING.md
├── README.md
└── .gitignore
```

## Application Architecture

The application separates request handling, authentication,
business logic, database operations and presentation.

- app.py manages Flask routes, sessions, CSRF validation,
  requests and responses.
- auth_service.py manages account registration, authentication
  and password verification.
- expense_service.py manages expense validation, CRUD operations,
  spending summaries and monthly budget calculations.
- database.py manages database connections and table initialization.
- templates/ contains the application interface.
- static/ contains styling and client-side interactions.

## Database Design

The application uses SQLite with three database tables.

### Users

| Column | Data Type | Constraint |
|---|---|---|
| id | INTEGER | Primary Key |
| username | TEXT | Unique, Not Null |
| password_hash | TEXT | Not Null |

### Expenses

| Column | Data Type | Constraint |
|---|---|---|
| id | INTEGER | Primary Key |
| user_id | INTEGER | Foreign Key |
| title | TEXT | Not Null |
| amount_paise | INTEGER | Greater than zero |
| category | TEXT | Predefined category |
| expense_date | TEXT | Not Null |
| description | TEXT | Optional |

### Monthly Budgets

| Column | Data Type | Constraint |
|---|---|---|
| user_id | INTEGER | Foreign Key |
| month | TEXT | Not Null |
| budget_paise | INTEGER | Non-negative |

The monthly_budgets table uses a composite primary key
consisting of user_id and month.

Each expense and monthly budget belongs to an individual
user through the user_id foreign key.

Monetary values are stored as integer paise to prevent
floating-point precision errors.

The expenses_auth.db database is automatically initialized
when the application starts.

Database files and secret keys are excluded from version control.

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/vishnuvardhanreddy-9/Personal-Expense-Tracker.git
cd Personal-Expense-Tracker
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

macOS and Linux:

```bash
source venv/bin/activate
```

Windows Command Prompt:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open the application

Visit the following address in your browser:

http://127.0.0.1:5000

Register a new account and log in to access the dashboard.

No separate database installation is required.

## Application Usage

1. Register a new account.
2. Log in using your username and password.
3. Select a month and configure your monthly budget.
4. Add expenses with the required details.
5. Review your spending summary and remaining budget.
6. Search, filter, edit or delete expenses as required.
7. Log out after completing your activities.

## Assumptions

- The application is primarily designed for college students.
- Each registered user manages their expenses independently.
- All monetary transactions are recorded in Indian Rupees.
- Expenses must have a positive amount.
- Monetary inputs support up to two decimal places.
- Monthly budgets are maintained separately for each user and month.
- A monthly budget can be zero.
- Expense descriptions are optional.
- The overall summary includes all expenses of the logged-in user.
- Search and filtering affect expense history without changing
  the overall spending summary.
- Users can continue recording expenses after exceeding their budget.
- The maximum permitted expense or budget amount is Rs. 1 crore.
- Newly registered users begin with an empty expense history.

## Independent Thinking Challenge

### 1. What assumptions did you make while developing the application?

I assumed that the application would primarily be used by
college students to manage their personal expenses in
Indian Rupees.

I selected a lightweight technology stack to keep the
application simple, accessible and maintainable.

Authentication was introduced as an additional feature to
allow multiple users to independently manage their expenses
without accessing each other's records.

I also assumed that users should be able to continue recording
expenses after exceeding their monthly budget because the
application is intended to monitor spending rather than restrict it.

### 2. How would you handle a user entering the same expense twice?

Each expense is currently treated as a separate transaction
because genuine expenses may share the same title, amount,
category and date.

Automatically blocking matching transactions could prevent
users from recording legitimate expenses.

As an improvement, I would check for similar transactions
belonging to the same user before saving an expense and
display a confirmation warning when a potential duplicate
is identified.

This would help prevent accidental duplication while allowing
valid transactions.

### 3. What should happen when the monthly budget is reduced below the amount already spent?

The updated budget should be saved without changing any
previously recorded expenses.

The application should recalculate the remaining budget and
display a negative balance with an overspending warning.

Existing expenses represent actual spending and should not
be modified simply because the budget has changed.

### 4. What would you improve if you had another two days?

I would focus on improving the application through:

- A reusable automated test suite.
- Category-wise spending charts.
- CSV expense export.
- Potential duplicate expense warnings.
- Improved mobile expense history presentation.
- Preserving form inputs when backend validation fails.
- Login rate limiting and password recovery functionality.

These improvements would enhance reliability, security and
usability without adding unnecessary complexity.

### 5. What was the most challenging part of the assignment, and how did you resolve it?

One of the main challenges was ensuring accurate monetary
calculations and maintaining consistent summaries after
editing or deleting expense records.

To avoid floating-point precision issues, monetary values
are converted into integer paise before database storage.

The spending summary and remaining budget are recalculated
from the stored records whenever the dashboard is loaded.

Another challenge was ensuring that authenticated users could
only access their own records. This was addressed by associating
expenses and budgets with a user ID and applying ownership
checks to database operations.

Separating the business logic from Flask routes also made
the application easier to understand, maintain and test.

## Testing

The application was tested through manual browser interactions
and backend validation commands.

Testing covers:

- Expense creation, editing and deletion.
- Spending summaries and category calculations.
- Search and filtering.
- Monthly budget calculations.
- Overspending warnings.
- Invalid input handling.
- Decimal precision.
- Database persistence.
- User registration and authentication.
- Unauthorized dashboard access.
- Cross-account expense access restrictions.
- CSRF validation.

Backend security checks were performed using the Flask test
client and a temporary SQLite database.

Detailed test scenarios and recorded results are available
in [TESTING.md](TESTING.md).

## Screenshots

Screenshots demonstrating the core application features
and testing scenarios are available in the
[screenshots](screenshots/) directory.

These screenshots were captured during the original expense
tracker development, before authentication was introduced.

## Known Limitations

- Automatic duplicate expense detection is not implemented.
- Expenses cannot currently be exported to CSV.
- Advanced charts and recurring expenses are not implemented.
- Password recovery and email verification are not available.
- Login rate limiting is not implemented.
- Backend validation errors may require users to re-enter
  their form details.
- SQLite is suitable for this assessment but may require
  replacement for larger-scale concurrent usage.
- The hosted application is intended for demonstration
  purposes rather than production financial use.

## AI Assistance

AI-assisted development tools were used to help plan the project structure, draft implementation code, understand validation logic, troubleshoot issues and prepare documentation.

The application was implemented and executed locally, with manual testing and backend validation performed to verify its functionality.

## Author

Metta Vishnuvardhan Reddy
