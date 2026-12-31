# Reveal — Fake Job Detection & Recruitment Safety

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Django](https://img.shields.io/badge/Django-5.2-092E20)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Version](https://img.shields.io/badge/Reveal-V7-8064ef)

Reveal is a web-based recruitment safety application developed as a final-year B.Tech project. It helps students, graduates and other job seekers identify warning signs in online job advertisements and make more informed decisions before applying.

## Project objectives

- Identify common recruitment scam indicators in job advertisements.
- Provide understandable warning scores and practical safety guidance.
- Help job seekers maintain screening history and explore career options.
- Provide administrators with account management and activity reports.

## Features

| Module | Functionality |
| --- | --- |
| User interface | Responsive futuristic design, dark/light mode and shared navigation |
| Job seeker accounts | Registration, login, administrator approval and profile editing |
| Job screening | Paste advertisement text, receive a warning score and matched indicators |
| Reports | Personal screening history and CSV export |
| Career exploration | Search, filter and save career roles from an educational catalog |
| Safety Center | Interactive employer verification checklist and scam awareness |
| Feedback and surveys | User ratings, feedback and recruitment experience surveys |
| Administration | Approve, restrict or remove accounts; view activity, survey and feedback summaries |
| Support | Help information, FAQs and detailed project information |

## How it works

1. Register a job seeker account.
2. An administrator approves the account.
3. Sign in and paste a job advertisement (20–12,000 characters).
4. The screening engine checks for configured warning patterns.
5. Review the score, matched warning signs and recommended verification steps.
6. View screening history or export a CSV report.

### Screening methodology

The current implementation uses transparent, weighted regular-expression rules:

| Warning indicator | Weight |
| --- | ---: |
| Upfront payment request | 40 |
| Unusual hiring promise | 25 |
| Sensitive information request | 35 |
| Pressure language | 15 |

Each matched category contributes its weight once. The total is capped at 100. The score is a heuristic warning indicator, not a probability of fraud. A low score does not guarantee authenticity.

**Current scope:** This version does not include a trained machine learning classifier, live job scraping or live vacancy recommendations. Supervised ML classification is a future research direction.

## Technology stack

- Frontend: HTML, CSS, JavaScript and Django templates
- Backend: Python, Django 5.2 (declared dependency)
- Database: SQLite
- Additional dependency: Pillow
- Version control: Git and GitHub

## System architecture

```mermaid
flowchart TD
    A[Job seeker] --> B[Django web interface]
    B --> C[Authentication and approval]
    C --> D[Text screening engine]
    D --> E[Warning score and explanations]
    E --> F[Screening history and CSV reports]
    F --> G[(SQLite database)]
    H[Administrator] --> I[Account management and reports]
    I --> G
```

## Installation and setup

### Windows — recommended

Install Git and Python 3.11 or 3.12, then open Command Prompt:

```cmd
git clone https://github.com/Kanakgoyal27/Fake-Job-Detection-Using-Machine-Learning.git
cd Fake-Job-Detection-Using-Machine-Learning
start-windows.bat
```

The launcher creates a virtual environment, installs dependencies, generates a local secret key, applies database migrations, creates an administrator if needed, checks Django configuration and starts the development server.

The existing launcher uses port 8000. To avoid conflicts with older running servers, port **8001** is recommended. After initial setup, stop the launcher server with Ctrl+C, then run the following from the project directory:

```cmd
set DJANGO_DEBUG=1
set /p DJANGO_SECRET_KEY=<.local-secret
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```

Open **http://127.0.0.1:8001/** in your browser. Keep the server window open.

### Administrator access

On the first startup, the launcher creates the administrator username **admin** with a randomly generated password displayed in CMD. Save it securely. Existing administrator passwords are not overwritten.

Open http://127.0.0.1:8001/admin-login to sign in when using the recommended port. Use Accounts to approve registered job seekers.

To reset the administrator password, open a separate CMD window in the project directory after initial setup:

```cmd
set DJANGO_DEBUG=1
.venv\Scripts\python.exe manage.py changepassword admin
```

If login fails after a password reset, stop older Django servers, start the project on port 8001 as shown above, and try the admin login in an incognito window with manually entered credentials.

### Manual Windows setup

Run these commands individually from the project directory:

```cmd
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
if not exist .local-secret python -c "import secrets; from pathlib import Path; Path('.local-secret').write_text(secrets.token_urlsafe(48))"
set DJANGO_DEBUG=1
python manage.py migrate
python setup_admin.py
python manage.py check
python manage.py runserver 127.0.0.1:8001
```

## Project structure

```text
.
├── adminapp/           # Administrator views and management
├── jobseakerapp/       # Accounts, screening, surveys and feedback
├── mainapp/            # Public website pages
├── webscraping/        # Django settings and URL configuration
├── assets/
│   ├── static/         # Styles and JavaScript
│   └── templates/      # Website page templates
├── manage.py
├── requirements.txt
├── setup_admin.py
├── create-admin.bat
├── start-windows.bat
├── TEST-RESULTS.txt
└── README.md
```

## Testing

After initial setup:

```cmd
set DJANGO_DEBUG=1
.venv\Scripts\python.exe manage.py check
.venv\Scripts\python.exe manage.py test
```

The repository's recorded V7 verification reports three passing automated tests on Django 4.1.3 and a passing JavaScript syntax check. These historical results are not a fresh verification on the target Django 5.2 environment.

## Privacy and limitations

- Local database records, secret keys and real passwords should never be committed.
- The Safety Center checklist resets when the page reloads.
- Career suggestions are educational examples, not verified job openings.
- Screening cannot verify employer identity or guarantee that a vacancy is genuine.
- This is an academic local-development application; production deployment requires additional security configuration.

## Future scope

- Train and evaluate supervised text classifiers using labeled recruitment advertisements.
- Measure precision, recall, F1-score and false positives on held-out data.
- Explore employer verification and authorized job-platform integrations.
- Add richer analytics and production deployment.

## Development team

**Dronacharya Group of Institutions, Greater Noida**  
B.Tech — Computer Science and Engineering (Artificial Intelligence & Machine Learning)

| Team member |
| --- |
| Kanak Goyal |
| Sanskar Singh |
| Kartik Gulati |

---

Reveal — supporting safer and more informed career decisions.
