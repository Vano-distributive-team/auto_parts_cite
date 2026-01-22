# Motuz Motors

Motuz Motors – это интернет-магазин автозапчастей, предлагающий широкий ассортимент деталей для различных марок автомобилей.

Среди основных функций приложения:

- Предоставление списка автозапчастей и их аналогов.
- Оформление заказа с доставкой.
- Поиск по каталогу.

## Стек

- Django - back & front.
- Figma - дизайн.
- Postgres - DB.
- Docker & Docker Compose - deploy.
- Nginx - proxy.
- Gunicorn - runner.
- GitHub actions, workflows & pre-commit hooks - CI.

## Галерея

Страница сайта.

<img width="1904" height="928" alt="image" src="https://github.com/user-attachments/assets/c96c2825-0bfe-4392-b371-fe302217f257" />

Предполагаемое развертывание приложения (реализовано через docker compose).

<img width="286" height="201" alt="image" src="https://github.com/user-attachments/assets/a94d2c0e-a226-496e-b4ea-c2259e0105ef" />

## Дорожная карта

Семестр I:

- Реализация основного функционала приложения.

Семестр II:

- Обеспечение безопасности приложения.
- Отладка CI/CD последовательности development-stage-deploy.

## Инструкции для разработчика

### Начало работы

1. Клонировать репозиторий.
2. Установить зависимости:
	1. `python -m venv env`
	2. `source ./env/bin/activate`
	3. `pip install -r requirements-dev.txt`
3. Настроить переменные окружения:
	1. `cd auto_parts_site_project`
	2. `cp .env.example .env; cp .env.example ../.env`
4. Установить `pre-commit`: `pre-commit install`.
5. Запустить `pytest --looponfail` или `pytest -f`.
6. Запустить `python manage.py runserver`.
7. Писать код по TDD, где применимо.

При коммитах будут запускаться pre-commit hooks. Вероятно, что файлы будут отформатированы, а коммит прервется. Необходимо повторить `git add` для изменившихся файлов и повторить `git commit`.

### Резервирование

Пример сценария резервирования БД можно найти в директории backup.

Для запуска сценария резервирования:

1. `cd backup`
2. `./usecase.sh`
3. `./clearing_after_usecase.sh`

### Отладка

Если что-то не работает, можно попробовать другие команды.

Импортировать части из БД:

```bash
python manage.py import_parts
python manage.py shell -c "from auto_parts.models import AutoPart; print(f'Количество запчастей в базе: {AutoPart.objects.count()}')"
```

Удалить дубликаты если есть:

```bash
python manage.py shell -c "from auto_parts.models import AutoPart; AutoPart.objects.all().delete()" && python manage.py import_parts
```

Обновить миграции:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Инструкции для развертывания

Для развертывания приложения:

1. `cd deploy`
2. `docker compose up -d`

## Используемые ресурсы

- https://www.pythonanywhere.com/
- https://www.conventionalcommits.org/en/v1.0.0/
- https://12factor.net/
- Продукты анализа Iteration Zero по материалам интернета.

## Участники

Проект реализуется силами следующих студентов:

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

## Лицензия

GNU General Public License v3.0
