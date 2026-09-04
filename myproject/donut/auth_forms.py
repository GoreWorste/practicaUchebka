from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm


class RussianUserCreationForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Имя пользователя'
        self.fields['username'].help_text = (
            'Обязательное поле. Не более 150 символов. '
            'Только буквы, цифры и символы @/./+/-/_'
        )
        self.fields['password1'].label = 'Пароль'
        self.fields['password1'].help_text = (
            '<ul>'
            '<li>Пароль не должен быть слишком похож на другую личную информацию.</li>'
            '<li>Пароль должен содержать минимум 8 символов.</li>'
            '<li>Пароль не должен быть слишком простым.</li>'
            '<li>Пароль не может состоять только из цифр.</li>'
            '</ul>'
        )
        self.fields['password2'].label = 'Подтверждение пароля'
        self.fields['password2'].help_text = 'Введите тот же пароль ещё раз для проверки.'


class RussianAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Имя пользователя'
        self.fields['password'].label = 'Пароль'
