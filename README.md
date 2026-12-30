# Travel Together – Travel Group Social System

A Django MVP for discovering travel groups, creating public/private groups, requesting membership, moderating members, and chatting.

## Requirements
- Python 3.10+
- Django (installed from `requirements.txt`)
- Optional: MySQL Server and a C compiler/build tools for `mysqlclient`

## Run locally (quick start with SQLite)
1. Extract the ZIP and open a terminal in this folder.
2. Create and activate a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install: `pip install -r requirements.txt`
   - If `mysqlclient` fails to install and you are using SQLite, install Django only: `pip install "Django>=5.1,<6.0"`.
4. Run:
   `python manage.py migrate`
   `python manage.py createsuperuser` (optional, for admin)
   `python manage.py runserver`
5. Open http://127.0.0.1:8000/

## Use MySQL
1. Create a database named `travel_together` with UTF-8 support.
2. Install the MySQL driver: `pip install mysqlclient`.
3. Set environment variables before starting Django:
   - `DB_ENGINE=mysql`
   - `DB_NAME=travel_together`
   - `DB_USER=your_mysql_user`
   - `DB_PASSWORD=your_mysql_password`
   - `DB_HOST=127.0.0.1`
   - `DB_PORT=3306`
4. Run `python manage.py migrate` and `python manage.py runserver`.

## Main features
- User registration, login and logout
- Search by group name/destination and filter by category
- Create public or private travel groups
- Public group membership and private join requests
- Owner moderation: Pending, Approved, Rejected, Blocked
- Approved members can view members and group chat and post messages
- Django admin at `/admin/`

## Notes before public deployment
This is a learning/demo MVP. Configure a strong secret key, `DEBUG=False`, production `ALLOWED_HOSTS`, HTTPS, secure cookies, database backups, rate limiting and deployment static-file handling before publishing. Add tests and email verification before using with real travellers.
