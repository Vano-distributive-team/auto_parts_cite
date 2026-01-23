Motuz Motors online auto parts store, deployed using docker containers.

[Russian README](README.md)

Among the main features of the application are:

- Providing a list of auto parts and their analogues.
- Making an order with delivery.
- Search through the catalog.

# Stack

- Django - backend framework.
- Figma - design.
- Postgres - DB.
- Docker & Docker Compose - deploy.
- Nginx - reverse proxy, tls provider, firewall.
- Gunicorn - production web server.
- GitHub actions, workflows & pre-commit hooks - CI.
- PythonAnywhere (wSGI + Nginx), dockerhub - CD.

# Gallery

The site page.

<img width="1904" height="928" alt="image" src="https://github.com/user-attachments/assets/c96c2825-0bfe-4392-b371-fe302217f257" />

Application infrastructure (implemented via docker compose).

<img width="286" height="201" alt="image" src="https://github.com/user-attachments/assets/a94d2c0e-a226-496e-b4ea-c2259e0105ef" />

# Instructions for deployment

To deploy the application, you will need docker and docker-compose.

1. Clone the repository.
2. `cd deploy`
3. `docker compose up -d`

# Instructions for development

## Getting started

1. Clone the repository.
2. Install dependencies:
	1. `python -m venv env'
2. Activate the virtual environment:
- `source ./env/bin/activate` for Linux bash.
		- `.\env\Scripts\activate.bat` for Windows cmd.
		- `.\env\Scripts\Activate.ps1` for Windows PowerShell.
	3. `pip install -r requirements-dev.txt`
3. Set up environment variables:
	1. `cd auto_parts_site_project`
	2. `cp .env.example .env; cp .env.example ../.env; cp .env.example ../infrastructure/.env; cp .env.example ../infrastructure/deploy/.env`
4. Install `pre-commit': `pre-commit install'.
5. Update Django migrations:
``bash
cd auto_parts_site_project
python manage.py makemigrations
python manage.py migrate
``
6. Run `pytest --looponfail` or `pytest -f` in a separate terminal to monitor the tests.
7. Start the python server manage.py runserver`.
8. Write TDD code, where applicable.

Pre-commit hooks will be triggered during commits. It is likely that the files will be formatted and the commit will abort. Repeat the `git add` for the changed files and repeat the `git commit'.

# Reservation

The DB backup scripts can be found in the infrastructure/backup directory.

To run the backup script:

1. `cd backup`
2. `./usecase.sh`
3. `./clearing_after_usecase.sh`

# Problem solving

If something doesn't work, you can try the following commands.

Import details from the database:

``bash
python manage.py import_parts
python manage.py shell -c "from auto_parts.models import AutoPart; print(f'Number of spare parts in the database: {AutoPart.objects.count()}')"
``

Re-import the details:

```bash
python manage.py shell -c "from auto_parts.models import AutoPart; AutoPart.objects.all().delete()" && python manage.py import_parts
```

Update migrations:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

# Resources used

- https://www.pythonanywhere.com/
- https://www.conventionalcommits.org/en/v1.0.0/
- https://12factor.net/

# Participants

The project was implemented by the following students:

Semester I:

- Ivan Evseev
- Korovkin Nikolay
- Ilya Motuz
- Romanov Andrey
- Ernest Fedorov

Semester II:

- Ivan Evseev
- Bogdan Puchkov
- Daniel Pozdeev
- Stepanov Nikolay

# License

GNU General Public License v3.0
