Интернет-магазин автозапчастей Motuz Motors, развернутый с помощью docker контейнеров.

[English README](README.en.md)

Среди основных функций приложения:

- Предоставление списка автозапчастей и их аналогов.
- Оформление заказа с доставкой.
- Поиск по каталогу.

# Стек

- Django - backend framework.
- Figma - дизайн.
- Postgres - DB.
- Docker & Docker Compose - deploy.
- Nginx - reverse proxy, tls provider, firewall.
- Gunicorn - production web server.
- GitHub actions, workflows & pre-commit hooks - CI.
- PythonAnywhere (wSGI + Nginx), dockerhub - CD.

# Галерея

Страница сайта.

<img width="1904" height="928" alt="image" src="https://github.com/user-attachments/assets/c96c2825-0bfe-4392-b371-fe302217f257" />

Инфраструктура приложения (реализовано через docker compose).

<img width="286" height="201" alt="image" src="https://github.com/user-attachments/assets/a94d2c0e-a226-496e-b4ea-c2259e0105ef" />

# Инструкции для развертывания

Для развертывания приложения понадобится docker и docker-compose.

1. Клонировать репозиторий.
2. `cd deploy`
3. `docker compose up -d`

# Инструкции для разработки

## Начало работы

1. Клонировать репозиторий.
2. Установить зависимости:
	1. `python -m venv env`
	2. Активировать виртуальное окружение:
		- `source ./env/bin/activate` для Linux bash.
		- `.\env\Scripts\activate.bat` для Windows cmd.
		- `.\env\Scripts\Activate.ps1` для Windows PowerShell.
	3. `pip install -r requirements-dev.txt`
3. Настроить переменные окружения:
	1. `cd auto_parts_site_project`
	2. `cp .env.example .env; cp .env.example ../.env; cp .env.example ../infrastructure/.env; cp .env.example ../infrastructure/deploy/.env`
4. Установить `pre-commit`: `pre-commit install`.
5. Обновить миграции Django:
```bash
cd auto_parts_site_project
python manage.py makemigrations
python manage.py migrate
```
6. Запустить `pytest --looponfail` или `pytest -f` в отдельном терминале для мониторинга тестов.
7. Запустить сервер `python manage.py runserver`.
8. Писать код по TDD, где применимо.

При коммитах будут запускаться pre-commit hooks. Вероятно, что файлы будут отформатированы, а коммит прервется. Необходимо повторить `git add` для изменившихся файлов и повторить `git commit`.

# Резервирование

Сценария резервирования БД можно найти в директории infrastructure/backup.

Для запуска сценария резервирования:

1. `cd backup`
2. `./usecase.sh`
3. `./clearing_after_usecase.sh`

# Решение проблем

Если что-то не работает, можно попробовать следующие команды.

Импортировать детали из БД:

```bash
python manage.py import_parts
python manage.py shell -c "from auto_parts.models import AutoPart; print(f'Количество запчастей в базе: {AutoPart.objects.count()}')"
```

Заново импортировать детали:

```bash
python manage.py shell -c "from auto_parts.models import AutoPart; AutoPart.objects.all().delete()" && python manage.py import_parts
```

Обновить миграции:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

# Используемые ресурсы

- https://www.pythonanywhere.com/
- https://www.conventionalcommits.org/en/v1.0.0/
- https://12factor.net/

# Участники

Проект реализован силами следующих студентов:

Семестр I:

- Евсеев Иван
- Коровкин Николай
- Мотуз Илья
- Романов Андрей
- Фёдоров Эрнест

Семестр II:

- Евсеев Иван
- Пучков Богдан
- Поздеев Даниил
- Степанов Николай

# Лицензия

GNU General Public License v3.0
