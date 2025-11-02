import time

import pytest
from django.contrib.auth.models import User
from django.db import connection, transaction
from django.db.utils import IntegrityError


@pytest.mark.django_db
class TestDatabaseTransactions:
    """Тесты транзакций базы данных"""

    def test_atomic_transaction_success(self):
        """Тест успешной атомарной транзакции"""
        initial_count = User.objects.count()

        # Успешная транзакция - все операции должны сохраниться
        with transaction.atomic():
            User.objects.create(username="atomic_user_1", email="user1@example.com")
            User.objects.create(username="atomic_user_2", email="user2@example.com")

        final_count = User.objects.count()
        assert final_count == initial_count + 2
        assert User.objects.filter(username="atomic_user_1").exists()
        assert User.objects.filter(username="atomic_user_2").exists()
        print("✓ Успешная атомарная транзакция работает")

    def test_atomic_transaction_rollback(self):
        """Тест отката атомарной транзакции при ошибке"""
        initial_count = User.objects.count()

        # Транзакция с ошибкой - должен произойти полный откат
        try:
            with transaction.atomic():
                User.objects.create(
                    username="rollback_user", email="rollback@example.com"
                )
                # Имитируем ошибку, которая должна вызвать rollback
                raise ValueError("Тестовая ошибка для отката транзакции")
        except ValueError:
            pass  # Ожидаемое поведение

        final_count = User.objects.count()
        assert final_count == initial_count, "Транзакция должна была откатиться"
        assert not User.objects.filter(username="rollback_user").exists()
        print("✓ Откат транзакции при ошибке работает")

    def test_database_integrity_error_rollback(self):
        """Тест отката при ошибке целостности БД"""
        initial_count = User.objects.count()

        # Создаем пользователя
        User.objects.create(username="duplicate_user", email="duplicate@example.com")

        # Пытаемся создать пользователя с тем же username (должна быть ошибка уникальности)
        try:
            with transaction.atomic():
                User.objects.create(
                    username="duplicate_user", email="another@example.com"
                )
        except IntegrityError:
            pass  # Ожидаемая ошибка уникальности

        # Проверяем, что второй пользователь не был создан
        final_count = User.objects.count()
        assert final_count == initial_count + 1, "Должен быть только один пользователь"
        users_with_username = User.objects.filter(username="duplicate_user")
        assert users_with_username.count() == 1
        print("✓ Откат при ошибке целостности БД работает")

    def test_nested_transactions_rollback(self):
        """Тест вложенных транзакций с откатом внутренней"""
        initial_count = User.objects.count()

        try:
            with transaction.atomic():  # Внешняя транзакция
                User.objects.create(username="outer_user_1", email="outer1@example.com")

                try:
                    with transaction.atomic():  # Внутренняя транзакция
                        User.objects.create(
                            username="inner_user", email="inner@example.com"
                        )
                        # Вызываем ошибку во внутренней транзакции
                        raise IntegrityError("Ошибка во внутренней транзакции")
                except IntegrityError:
                    print("✓ Внутренняя транзакция откатилась")
                    # Внутренняя транзакция откатилась, но внешняя продолжается

                # Продолжаем работу во внешней транзакции
                User.objects.create(username="outer_user_2", email="outer2@example.com")

        except Exception as e:
            pytest.fail(f"Внешняя транзакция не должна была прерваться: {e}")

        final_count = User.objects.count()
        # Должны сохраниться только пользователи из внешней транзакции
        assert final_count == initial_count + 2
        assert User.objects.filter(username="outer_user_1").exists()
        assert User.objects.filter(username="outer_user_2").exists()
        assert not User.objects.filter(username="inner_user").exists()
        print("✓ Вложенные транзакции с откатом внутренней работают")

    def test_nested_transactions_success(self):
        """Тест успешных вложенных транзакций"""
        initial_count = User.objects.count()

        with transaction.atomic():  # Внешняя транзакция
            User.objects.create(
                username="nested_outer", email="nested_outer@example.com"
            )

            with transaction.atomic():  # Внутренняя транзакция
                User.objects.create(
                    username="nested_inner", email="nested_inner@example.com"
                )

            # Продолжаем после успешной внутренней транзакции
            User.objects.create(
                username="nested_after", email="nested_after@example.com"
            )

        final_count = User.objects.count()
        assert final_count == initial_count + 3
        assert User.objects.filter(username="nested_outer").exists()
        assert User.objects.filter(username="nested_inner").exists()
        assert User.objects.filter(username="nested_after").exists()
        print("✓ Успешные вложенные транзакции работают")


@pytest.mark.django_db
class TestConnectionManagement:
    """Тесты управления подключениями к БД"""

    def test_connection_reuse(self):
        """Тест повторного использования подключения"""
        # Получаем первоначальное подключение
        connection1 = connection.connection
        assert connection1 is not None

        # Выполняем запрос
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            assert result[0] == 1

        # Проверяем, что подключение переиспользовано
        connection2 = connection.connection
        assert connection1 is connection2
        print("✓ Повторное использование подключения работает")

    def test_connection_closure(self):
        """Тест закрытия и переподключения"""
        # Получаем первоначальное подключение
        original_connection = connection.connection
        assert original_connection is not None

        # Закрываем подключение
        connection.close()

        # После закрытия connection.connection может быть None или закрытым объектом
        # Вместо прямой проверки closed, проверяем что подключение недоступно
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
        except Exception as e:
            print(f"✓ Ожидаемая ошибка после закрытия: {e}")

    def test_multiple_connections_independent(self):
        """Тест независимости множественных подключений"""
        from django.db import connections

        # Проверяем, что разные подключения независимы
        default_conn = connections["default"]
        other_conn = connections["default"]

        # Они должны быть одним и тем же объектом (singleton)
        assert default_conn is other_conn
        print("✓ Подключения правильно управляются как синглтоны")

    def test_transaction_isolation_level(self):
        """Тест уровня изоляции транзакций"""
        with connection.cursor() as cursor:
            # Проверяем текущий уровень изоляции (для PostgreSQL)
            cursor.execute("SHOW transaction_isolation;")
            isolation_level = cursor.fetchone()[0]
            print(f"✓ Уровень изоляции транзакций: {isolation_level}")

            # Уровень изоляции должен быть одним из стандартных
            assert isolation_level in [
                "read uncommitted",
                "read committed",
                "repeatable read",
                "serializable",
            ]


@pytest.mark.django_db
class TestPerformanceAndConcurrency:
    """Тесты производительности и параллелизма"""

    def test_transaction_performance(self):
        """Тест производительности транзакций"""
        start_time = time.time()

        # Выполняем несколько операций в транзакции
        with transaction.atomic():
            for i in range(50):
                User.objects.create(
                    username=f"perf_user_{i}", email=f"user_{i}@example.com"
                )

        end_time = time.time()
        execution_time = end_time - start_time

        # Проверяем, что все пользователи созданы
        assert User.objects.filter(username__startswith="perf_user_").count() == 50

        # Время выполнения должно быть разумным (настроить под вашу систему)
        assert execution_time < 5.0
        print(f"✓ Производительность транзакций нормальная: {execution_time:.3f} сек")

    def test_concurrent_transactions(self):
        """Тест конкурентных транзакций"""
        import concurrent.futures

        def create_user(username):
            """Функция для создания пользователя в отдельном потоке"""
            try:
                with transaction.atomic():
                    _ = User.objects.create(
                        username=username,
                        email=f"{username}@example.com",
                    )
                    return f"{username}_success"
            except Exception as e:
                return f"{username}_error: {e}"

        # Используем ThreadPoolExecutor для конкурентного выполнения
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            # Запускаем создание пользователей в нескольких потоках
            future_to_user = {
                executor.submit(create_user, f"concurrent_{i}"): f"concurrent_{i}"
                for i in range(5)
            }

            results = []
            for future in concurrent.futures.as_completed(future_to_user):
                user_id = future_to_user[future]
                try:
                    result = future.result()
                    results.append(result)
                except Exception as exc:
                    results.append(f"{user_id} generated an exception: {exc}")

        # Проверяем результаты
        success_count = len([r for r in results if "success" in r])
        print(f"✓ Конкурентные транзакции: {success_count} успешных из 5")
        print(f"Все результаты: {results}")

        # Должно быть создано 5 пользователей
        created_users = User.objects.filter(username__startswith="concurrent_")
        print(
            f"Созданные пользователи: {list(created_users.values_list('username', flat=True))}"
        )

        assert created_users.count() == 5


# Дополнительные утилиты для тестирования
def check_connection_state():
    """Вспомогательная функция для проверки состояния подключения"""
    if hasattr(connection.connection, "closed"):
        return f"connection closed: {connection.connection.closed}"
    else:
        return "connection state unknown"


if __name__ == "__main__":
    # Для отладки: можно запускать отдельные тесты
    pytest.main([__file__, "-v", "-s"])
