# Reveal — Fake Job Detection

Academic Django prototype for screening online job advertisements using rule-based screening and TextBlob feedback sentiment analysis. A trained fraud classifier has not been verified.

## Local setup
After obtaining the revised source package, install Python 3.11 or 3.12 and run `start-windows.bat`. It installs dependencies, creates a local secret, migrates SQLite and starts http://127.0.0.1:8000/.

## Verification
Django checks, SQLite migrations and public/authenticated route smoke tests passed with bundled Django 4.1.3 in isolation. Target Django 5.2 installation, Windows launcher and live scraping remain unverified. Not production-ready.

## Source status
Source and assets are pending publication and redistribution permission review. Retain original Codebook and third-party credits. Never publish private database records or credentials.

## Academic team
Kanak Goyal, Sanskar Singh and Kartik Gulati — Dronacharya Group of Institutions, CSE (AI & ML).

## Premium interface update
A combined local project package now includes the redesigned homepage, login pages and dashboards, with navy and violet styling. Python backend and detection logic are unchanged. The combined package excludes local databases, secrets and virtual environments. The updated interface has not yet been browser-tested or published to this repository; source and third-party asset redistribution permissions remain to be confirmed.

## New homepage
The redesigned standalone Django homepage template is now committed at `assets/templates/main/main-index.html`. It replaces sample job listings with recruitment safety guidance. The rest of the application is still pending publication; this repository alone is not runnable yet.
