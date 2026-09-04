from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .auth_forms import RussianAuthenticationForm, RussianUserCreationForm


class UserRegisterView(CreateView):
    form_class = RussianUserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')


class UserLoginView(LoginView):
    form_class = RussianAuthenticationForm
    template_name = 'registration/login.html'


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('main')
