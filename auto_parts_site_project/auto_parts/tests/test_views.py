from auto_parts.models import AutoPart
from django.contrib.auth.models import User
from django.test import RequestFactory, TestCase
from django.urls import reverse


# Тесты для views.py
class ViewsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Создаем тестовые данные
        for i in range(15):
            AutoPart.objects.create(
                name=f"Part {i}",
                article=f"ART-{i}",
                car_models=f"Model {i}",
                price=1000 + i * 100,
                category="engine" if i % 2 == 0 else "transmission",
            )

        # Создаем тестового пользователя
        User.objects.create_user(username="testuser", password="12345")

    def setUp(self):
        self.factory = RequestFactory()

    def test_index_view(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["random_parts"]), 10)

    def test_product_detail_view(self):
        part = AutoPart.objects.first()
        response = self.client.get(reverse("product_detail", args=[part.id]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["part"], part)

    def test_advanced_search_view(self):
        # Тест без параметров
        response = self.client.get(reverse("advanced_search"))
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context["filtered_parts"])

        # Тест с параметрами поиска
        response = self.client.get(
            reverse("advanced_search") + "?query=Part&min_price=1200&max_price=1500"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["filtered_parts"]), 4)

    def test_parts_list_view(self):
        # Тест без категории
        response = self.client.get(reverse("parts_list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["parts"]), 15)
        self.assertIsNone(response.context["category"])

        # Тест с категорией
        response = self.client.get(reverse("parts_list") + "?category=engine")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["parts"]), 8)
        self.assertEqual(response.context["category"], "Двигатель")

    def test_search_results_view(self):
        response = self.client.get(reverse("search_results") + "?query=Part+1")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.context["filtered_parts"]), 6)
        self.assertEqual(response.context["query"], "Part 1")

    def test_register_view(self):
        # GET запрос
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)

        # POST запрос с валидными данными
        response = self.client.post(
            reverse("register"),
            {
                "username": "newuser",
                "email": "new@test.com",
                "password1": "testpass123",
                "password2": "testpass123",
            },
        )
        # Редирект после успешной регистрации
        self.assertEqual(response.status_code, 302)

    def test_successful_login_view(self):
        response = self.client.post(
            reverse("login"), {"username": "testuser", "password": "12345"}, follow=True
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["user"].is_authenticated)

    def test_failed_login_view(self):
        response = self.client.post(
            reverse("login"),
            {"username": "testuser", "password": "wrongpassword"},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["user"].is_authenticated)
