import pytest
from django.contrib.auth.models import User
from django.test import Client


@pytest.fixture
def client():
    """Фикстура для Django test client"""
    return Client()


@pytest.fixture
def test_user():
    """Фикстура для тестового пользователя"""
    user = User.objects.create_user(
        username="testuser", email="test@example.com", password="testpass123"
    )
    return user


@pytest.fixture(autouse=True)
def enable_db_access_for_all_tests(db):
    """Автоматически включает доступ к БД для всех тестов"""
    pass
