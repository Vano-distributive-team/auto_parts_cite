from io import StringIO

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import RequestFactory, TestCase
from django.urls import reverse

from .forms import CustomUserCreationForm
from .models import AutoPart


# Тесты для forms.py
class CustomUserCreationFormTest(TestCase):
    def test_form_has_correct_fields(self):
        form = CustomUserCreationForm()
        self.assertIn("username", form.fields)
        self.assertIn("email", form.fields)
        self.assertIn("password1", form.fields)
        self.assertIn("password2", form.fields)

    def test_email_field_required(self):
        form = CustomUserCreationForm(
            data={
                "username": "testuser",
                "password1": "testpass123",
                "password2": "testpass123",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_clean_email_unique(self):
        User.objects.create_user("existing", "existing@test.com", "testpass123")
        form = CustomUserCreationForm(
            data={
                "username": "testuser",
                "email": "existing@test.com",
                "password1": "testpass123",
                "password2": "testpass123",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)
        self.assertEqual(
            form.errors["email"][0], "Пользователь с таким email уже существует."
        )

    def test_form_labels_translated(self):
        form = CustomUserCreationForm()
        self.assertEqual(form.fields["username"].label, "Имя пользователя")
        self.assertEqual(form.fields["password1"].label, "Пароль")
        self.assertEqual(form.fields["password2"].label, "Подтверждение пароля")

    def test_password_help_text_translated(self):
        form = CustomUserCreationForm()
        self.assertIn(
            "Ваш пароль должен содержать как минимум 8 символов",
            form.fields["password1"].help_text,
        )


# Тесты для models.py
class AutoPartModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Создаем тестовую запись
        AutoPart.objects.create(
            name="Test Part",
            article="TEST-001",
            car_models="Test Model 2010-2020",
            price=1000.00,
            category="engine",
        )

    def test_name_label(self):
        part = AutoPart.objects.get(id=1)
        field_label = part._meta.get_field("name").verbose_name
        self.assertEqual(field_label, "name")

    def test_category_choices(self):
        AutoPart.objects.get(id=1)
        self.assertIn(("engine", "Двигатель"), AutoPart.CATEGORY_CHOICES)

    def test_string_representation(self):
        part = AutoPart.objects.get(id=1)
        self.assertEqual(str(part), "Test Part (TEST-001)")

    def test_image_upload(self):
        image = SimpleUploadedFile(
            "test.jpg", b"file_content", content_type="image/jpeg"
        )
        part = AutoPart.objects.create(
            name="Part with Image",
            article="IMG-001",
            car_models="Test",
            price=500.00,
            image=image,
            category="body",
        )
        self.assertTrue(part.image.name.startswith("parts_images/"))

        part.image.delete()

    def test_default_values(self):
        part = AutoPart.objects.create(
            name="Default Test", article="DEF-001", car_models="Test", price=500.00
        )
        self.assertFalse(part.is_analog)
        self.assertEqual(part.category, "engine")
        self.assertEqual(part.manufacturer_article, "")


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


# Тесты для import_parts.py
class ImportPartsCommandTest(TestCase):
    def test_command_output(self):
        out = StringIO()
        call_command("import_parts", stdout=out)
        self.assertIn("Data imported successfully", out.getvalue())

    def test_parts_created(self):
        before = AutoPart.objects.count()
        self.assertEqual(before, 0)
        call_command("import_parts")
        self.assertNotEqual(AutoPart.objects.count(), before)

    def test_categorize_part_method(self):
        from auto_parts.management.commands.import_parts import Command

        cmd = Command()

        # Тест категоризации по названию
        self.assertEqual(cmd.categorize_part("Двигатель тест", "TEST"), "engine")
        self.assertEqual(
            cmd.categorize_part("Трансмиссия тест", "TEST"), "transmission"
        )
        self.assertEqual(cmd.categorize_part("Тормозной тест", "TEST"), "brakes")

        # Тест категоризации по артикулу
        self.assertEqual(cmd.categorize_part("Тест", "ENG-123"), "engine")
        self.assertEqual(cmd.categorize_part("Тест", "TR-123"), "transmission")
        self.assertEqual(cmd.categorize_part("Тест", "BOD-123"), "body")

        # Тест категории по умолчанию
        self.assertEqual(cmd.categorize_part("Тест", "UNKNOWN"), "engine")

    def test_part_data_integrity(self):
        call_command("import_parts")
        part = AutoPart.objects.first()
        self.assertIsNotNone(part.name)
        self.assertIsNotNone(part.article)
        self.assertIsNotNone(part.car_models)
        self.assertGreater(part.price, 0)
        self.assertIn(part.category, dict(AutoPart.CATEGORY_CHOICES).keys())
