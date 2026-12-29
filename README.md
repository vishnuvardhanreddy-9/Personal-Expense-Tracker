
# Personal Expense Tracker

## Project Overview

Personal Expense Tracker is a simple web application developed to help students manage their daily expenses and monthly spending budgets.

The application allows users to record, edit, delete, search and categorize expenses while monitoring their overall spending and remaining monthly budget.

The main objective is to provide an easy-to-use solution with accurate financial calculations, persistent data storage and appropriate input validation.

## Features

- Add, view, edit and delete expenses.
- Delete confirmation to prevent accidental removal.
- Display expenses in reverse chronological order.
- Six predefined expense categories.
- Total spending and expense count.
- Category-wise spending summary.
- Highest spending category.
- Search expenses by title.
- Filter expenses by category and date range.
- Set and update monthly budgets.
- Display remaining budget and overspending warnings.
- Frontend and backend input validation.
- Accurate decimal calculations.
- Persistent data storage.
- Responsive interface for desktop and mobile screens.

## Technologies Used

| Technology | Purpose | Reason for Selection |
|---|---|---|
| Python | Business logic | Simple, readable and easy to maintain |
| Flask | Backend development | Lightweight and suitable for small web applications |
| SQLite | Database | Persistent storage without a separate database server |
| HTML | Page structure | Simple and accessible user interface |
| CSS | Styling | Responsive design without external frameworks |
| JavaScript | Frontend validation | Lightweight client-side interactions |
| Jinja2 | Template rendering | Displays dynamic backend data in HTML |

## Project Structure

```text
Personal-Expense-Tracker/
├── app.py
├── database.py
├── expense_service.py
├── templates/
│   └── index.html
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

The application follows a simple separation of responsibilities.

- app.py handles Flask routes, requests and responses.
- expense_service.py handles validation, expense operations and budget calculations.
- database.py manages SQLite connections and database initialization.
- The templates and static directories handle presentation and user interaction.

## Database Design

The application uses two database tables.

### Expenses

| Column | Data Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| amount_paise | INTEGER |
| category | TEXT |
| expense_date | TEXT |
| description | TEXT |

### Monthly Budgets

| Column | Data Type |
|---|---|
| month | TEXT |
| budget_paise | INTEGER |

Monetary values are stored as integer paise instead of floating-point numbers to avoid precision errors during financial calculations.

The database is automatically initialized when the application starts.

## Setup Instructions

### 1. Clone the repository

Clone this repository using GitHub and navigate to the project directory.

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

Open the following address in a web browser:

http://127.0.0.1:5000

No separate database installation or configuration is required.

## Assumptions

- The application is intended for a single user.
- All monetary transactions are recorded in Indian Rupees.
- Expenses must have a positive amount.
- Monetary inputs support up to two decimal places.
- Monthly budgets are maintained separately for each month.
- A monthly budget can be zero.
- Expense descriptions are optional.
- The overall expense summary includes all recorded expenses.
- Search and filtering affect the expense history without changing the overall summary.
- Expenses can still be recorded after exceeding the monthly budget.
- The maximum allowed expense or budget amount is Rs. 1 crore.
- Authentication and multiple-user support are outside the current scope.

## Independent Thinking Challenge

### 1. What assumptions did you make while developing the application?

I assumed that the application would primarily be used by a single college student to manage personal expenses in Indian Rupees.

Based on this assumption, I avoided introducing authentication, complex database relationships and unnecessary frameworks.

I also assumed that users should be able to record expenses even after exceeding their monthly budget because the purpose of the application is to track spending rather than restrict it.

### 2. How would you handle a user entering the same expense twice?

Currently, each expense is treated as an independent transaction because two genuine expenses may have the same title, amount, category and date.

Automatically rejecting duplicate entries could prevent users from recording legitimate transactions.

As an improvement, I would check for similar existing expenses before saving a new record and display a warning asking the user to confirm whether the expense should be added.

This would help prevent accidental duplication without restricting valid transactions.

### 3. What should happen when the monthly budget is reduced below the amount already spent?

The updated budget should be saved without modifying or deleting any existing expenses.

The application should recalculate the remaining budget and display a negative balance along with an overspending warning.

Previously recorded expenses represent actual spending and should not be changed simply because the budget has been reduced.

### 4. What would you improve if you had another two days?

I would focus on adding automated tests, category-wise spending charts, CSV export and duplicate expense warnings.

I would also improve the mobile expense history layout and preserve entered form values when backend validation fails.

These improvements would enhance usability and reliability without unnecessarily increasing application complexity.

### 5. What was the most challenging part of the assignment, and how did you resolve it?

One of the main challenges was ensuring that monetary calculations remained accurate and that expense summaries reflected changes after editing or deleting records.

To avoid floating-point precision issues, monetary inputs are converted into integer paise before being stored in the database.

The summary and remaining budget are calculated from the stored records whenever the dashboard is loaded. This ensures that the displayed values reflect the current database state.

Separating the business logic from the Flask routes and user interface also helped make the application easier to understand and test.

## Testing

The application is tested through the web interface and Python backend validation commands.

Testing covers expense management, category summaries, filtering, monthly budget calculations and invalid inputs.

Detailed test scenarios and their recorded results are available in [TESTING.md](TESTING.md).

## Screenshots

Application screenshots demonstrating the main features and testing scenarios are available in the [screenshots](screenshots/) directory.

## Known Limitations

- The application currently supports a single user.
- Duplicate expense detection is not implemented.
- Expenses cannot be exported to CSV.
- Advanced charts and recurring expenses are not implemented.
- The application is intended to run locally and is not configured for public production deployment.
- Backend validation errors may require users to re-enter their form details.

These limitations are intentional to keep the application focused on the mandatory requirements.

## AI Assistance

AI-assisted development tools were used to help plan the project structure, draft implementation code, understand validation logic, troubleshoot issues and prepare documentation.

The application was implemented and executed locally, with manual testing and backend validation performed to verify its functionality.

## Author

Metta Vishnuvardhan Reddy


## User Authentication

The application supports individual user accounts, allowing
multiple users to manage their expenses independently.

### Authentication Features

- User registration, login and logout.
- Secure password hashing using Werkzeug.
- Flask session-based authentication.
- Unique usernames and password validation.
- Protected dashboard and expense management routes.
- User-specific expenses, spending summaries and monthly budgets.
- CSRF protection for all POST forms.
- Prevention of unauthorized cross-account access.

Newly registered users start with an empty expense history
and can independently configure their monthly budget.

## Live Application

https://vishnuvardhanreddy.pythonanywhere.com

The application is hosted on PythonAnywhere.

Users can create an account and log in to access their
personal expense dashboard.

## Database

The application uses SQLite with three tables:

- users
- expenses
- monthly_budgets

The authentication-enabled database is automatically created
when the application starts.

Database files are excluded from version control to protect
user information.
