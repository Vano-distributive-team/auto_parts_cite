from auto_parts.forms import CustomUserCreationForm
from django.contrib.auth.models import User
from django.test import TestCase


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
