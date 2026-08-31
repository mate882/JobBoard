# Job Board

A Django-based job board web application where users can create accounts, create companies and job listings, and apply for available jobs.

## Overview

This project is a full-stack web application built with **Python and Django**.

The application implements a basic job marketplace workflow where users can register, log in, create companies, publish job listings, and apply for jobs.

The project was built to practice:

* Django application architecture
* User authentication
* Database models and relationships
* CRUD operations
* Forms and validation
* Backend business logic
* User permissions
* Job application workflows
* Git and GitHub

## Technologies

* Python
* Django
* HTML
* CSS
* JavaScript
* SQLite / configured database
* Git

## Features

* User registration
* User login and logout
* User authentication
* Company creation
* Job creation
* Job listing
* Job application
* Database-backed job management
* Form validation
* Django templates
* User-specific functionality

## How It Works

The application starts without predefined jobs or companies.

### 1. Register

Create a new user account through the registration system.

### 2. Log In

Log in using the account you created.

### 3. Create a Company

Before creating a job, you can create a company associated with your account.

### 4. Create a Job

Once a company has been created, you can publish job listings for that company.

### 5. Apply for Jobs

Other registered users can view available job listings and submit applications.

This means the application is initially empty by design. Users create the content themselves while testing the system.

## Important: No Default Jobs

**There are no default jobs included in the database.**

After starting the application, the job board may appear empty.

This is expected.

To test the complete workflow:

1. Register an account.
2. Log in.
3. Create a company.
4. Create one or more jobs.
5. Log in with another account if desired.
6. Browse the available jobs.
7. Apply for a job.

## Installation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd JobBoard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

Install the project's required Python packages:

```bash
pip install -r requirements.txt
```

> Depending on your environment, you may need to install the required dependencies before the project will run successfully.

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Create a Superuser

If you want to access the Django administration panel:

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

### 6. Run the Development Server

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

## Testing the Application

Because the project does not include default jobs, the recommended way to test it is to create your own data.

### Basic workflow

```text
Register
   ↓
Log in
   ↓
Create Company
   ↓
Create Job
   ↓
View Job
   ↓
Apply for Job
```

For a more complete test, create two separate user accounts:

**User 1**

* Register
* Create a company
* Create a job

**User 2**

* Register
* Browse the job
* Apply for the position

This allows you to test the main job-board workflow from both sides.

## Project Structure

The project follows a standard Django architecture.

```text
JobBoard/
├── manage.py
├── requirements.txt
├── project/
├── application/
├── templates/
├── static/
└── ...
```

> The exact application and directory names may vary depending on the current repository structure.

## What I Built

This project gave me practical experience building a complete Django web application rather than isolated backend features.

I worked with:

* Django project structure
* Django applications
* Models
* Database relationships
* Authentication
* Forms
* Views
* Templates
* CRUD functionality
* User permissions
* Job creation and management
* Job application workflow
* Git and GitHub

## Project Status

**Completed educational/backend project.**

The project is provided as source code and can be run locally after installing its required dependencies.

## Notes

* No default jobs are included.
* No default companies are included.
* Users must create their own accounts and data.
* The project does not require private `.env` credentials for its basic setup.
* Additional Python dependencies may need to be installed before running the project.

## Running the Project

In short:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd JobBoard

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

For Windows, use:

```bash
venv\Scripts\activate
```

instead of the macOS/Linux activation command.

## License

This project is available for educational and portfolio purposes.
