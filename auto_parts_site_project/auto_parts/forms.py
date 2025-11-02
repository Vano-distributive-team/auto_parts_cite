from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")

    error_messages = {
        "password_mismatch": "Пароли не совпадают.",
        "password_too_short": "Пароль должен содержать как минимум 8 символов.",
        "password_too_common": "Этот пароль слишком простой и часто используется.",
        "password_entirely_numeric": "Пароль не может состоять только из цифр.",
        "password_too_similar": "Пароль слишком похож на имя пользователя.",
        "invalid_password": "Введите корректный пароль.",
        "duplicate_username": "Пользователь с таким именем уже существует.",
        "duplicate_email": "Пользователь с таким email уже существует.",
        "required": "Это поле обязательно для заполнения.",
    }

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Переводим подсказки для полей
        self.fields["username"].label = "Имя пользователя"
        self.fields["password1"].label = "Пароль"
        self.fields["password2"].label = "Подтверждение пароля"

        # Переводим подсказки для пароля
        self.fields["password1"].help_text = (
            """
        Ваш пароль должен содержать как минимум 8 символов.
        Пароль не должен быть слишком простым и распространенным.
        Пароль не может состоять только из цифр.
        """.strip()
        )
        self.fields["password2"].help_text = (
            "Введите тот же пароль, что и выше, для подтверждения."
        )

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(self.error_messages["duplicate_email"])
        return email
