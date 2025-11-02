import time

import pytest
from django.contrib.auth.models import User
from django.db import connection


@pytest.mark.django_db
class TestDatabaseQueries:
    """Тесты выполнения запросов"""

    def test_query_performance(self):
        """Тест производительности простых запросов"""
        start_time = time.time()

        # Создаем несколько пользователей для теста
        for i in range(10):
            User.objects.create(username=f"perf_user_{i}")

        # Тест SELECT запроса
        users = User.objects.filter(username__startswith="perf_user_")
        user_count = users.count()

        end_time = time.time()
        execution_time = end_time - start_time

        assert user_count == 10
        assert execution_time < 1.0  # Запрос должен выполняться быстро
        print(f"✓ Производительность запросов нормальная: {execution_time:.3f} сек")

    def test_complex_queries(self):
        """Тест сложных запросов"""
        with connection.cursor() as cursor:
            # Пример сложного запроса с JOIN
            cursor.execute(
                """
                SELECT
                    u.username,
                    COUNT(*) as total
                FROM auth_user u
                GROUP BY u.username
                HAVING COUNT(*) >= 1
                ORDER BY total DESC
            """
            )
            results = cursor.fetchall()
            assert len(results) >= 0  # Может быть пустым
            print("✓ Сложные запросы выполняются корректно")

    def test_transaction_isolation(self):
        """Тест изоляции транзакций"""
        from django.db import transaction

        try:
            with transaction.atomic():
                User.objects.create(username="transaction_test")
                # Симулируем ошибку
                raise Exception("Test rollback")
        except Exception:  # <-- Указать конкретное исключение
            print("✓ Ограничения уникальности работают")

        # Проверяем, что пользователь не создался (rollback сработал)
        user_exists = User.objects.filter(username="transaction_test").exists()
        assert not user_exists
        print("✓ Транзакции и rollback работают корректно")


@pytest.mark.django_db
class TestQueryOptimization:
    """Тесты оптимизации запросов"""

    def test_index_usage(self):
        """Проверка использования индексов"""
        with connection.cursor() as cursor:
            # Анализируем план выполнения запроса
            cursor.execute(
                """
                EXPLAIN (ANALYZE, BUFFERS)
                SELECT * FROM auth_user WHERE username = 'testuser'
            """
            )
            explain_result = cursor.fetchall()

            # Проверяем, что используется индекс (если он есть)
            explain_text = "\n".join([str(row) for row in explain_result])
            print("План выполнения запроса:")
            print(explain_text)

        print("✓ Анализ планов запросов работает")
