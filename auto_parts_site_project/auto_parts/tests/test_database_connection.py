import time

import pytest
from django.db import connection


class TestDatabaseConnection:
    """Тесты подключения к базе данных"""

    def test_database_connection(self):
        """Тест базового подключения к PostgreSQL"""
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
            assert result[0] == 1
            print("✓ Подключение к PostgreSQL успешно")
        except Exception as e:
            pytest.fail(f"Ошибка подключения к БД: {e}")

    def test_database_version(self):
        """Тест версии PostgreSQL"""
        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            version = cursor.fetchone()[0]
            print(f"✓ Версия PostgreSQL: {version}")
            assert "PostgreSQL" in version

    def test_database_name(self):
        """Тест имени базы данных"""
        db_name = connection.settings_dict["NAME"]
        assert db_name == "test_mydjangodb"  # Замените на ваше имя БД
        print(f"✓ Имя БД корректно: {db_name}")

    def test_database_user(self):
        """Тест пользователя базы данных"""
        with connection.cursor() as cursor:
            cursor.execute("SELECT current_user;")
            db_user = cursor.fetchone()[0]
            expected_user = "mydjangouser"  # Замените на вашего пользователя
            assert db_user == expected_user
            print(f"✓ Пользователь БД корректный: {db_user}")

    def test_connection_pooling(self):
        """Тест множественных подключений"""
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT count(*) FROM pg_stat_activity WHERE datname = current_database();"
            )
            active_connections = cursor.fetchone()[0]
            print(f"✓ Активные подключения: {active_connections}")
            assert active_connections >= 1


@pytest.mark.django_db
class TestDatabaseOperations:
    """Тесты операций с базой данных"""

    def test_migrations_applied(self):
        """Тест применения миграций"""
        try:
            # Проверяем, что таблица миграций существует
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT COUNT(*) FROM information_schema.tables
                    WHERE table_name = 'django_migrations'
                """
                )
                result = cursor.fetchone()
                assert result[0] == 1
                print("✓ Таблица миграций существует")
        except Exception as e:
            pytest.fail(f"Миграции не применены: {e}")

    def test_can_create_table(self):
        """Тест создания временной таблицы"""
        table_name = f"test_table_{int(time.time())}"

        with connection.cursor() as cursor:
            # Создаем временную таблицу
            cursor.execute(
                f"""
                CREATE TEMPORARY TABLE {table_name} (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100),
                    created_at TIMESTAMP DEFAULT NOW()
                )
            """
            )

            # Проверяем, что таблица создана
            cursor.execute(
                """
                SELECT COUNT(*) FROM information_schema.tables
                WHERE table_name = %s
            """,
                [table_name],
            )
            result = cursor.fetchone()
            assert result[0] == 1
            print("✓ Создание таблицы работает корректно")
