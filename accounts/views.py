from django.contrib.auth import get_user_model, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import Group
from django.contrib.auth.views import LoginView
from django.db import transaction
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DetailView, UpdateView

from accounts.forms import RegistrationForm, ProfileUpdateForm
from accounts.mixins import UserIsProfileOwnerMixin
from accounts.tasks import send_welcome_email

UserModel = get_user_model()

class SoftUniLoginView(LoginView):
    template_name = 'accounts/login.html'
    extra_context = {'page_title': 'Login | SoftUni Cup'}

class RegistrationView(CreateView):
    template_name = 'accounts/registration.html'
    extra_context = {'page_title': 'Registration | SoftUni Cup'}
    model = UserModel
    form_class = RegistrationForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        with transaction.atomic():
            guest_group = Group.objects.get(name='Guests')
            response = super().form_valid(form)
            self.object.groups.add(guest_group)
            transaction.on_commit(lambda: send_welcome_email.delay(self.object.id), robust=True)
        login(self.request, self.object)
        return response

class ProfileView(LoginRequiredMixin, UserIsProfileOwnerMixin, DetailView):
    template_name = 'accounts/profile.html'
    model = UserModel
    context_object_name = 'profile_user'
    extra_context = {'page_title': 'Profile | SoftUni Cup'}

class ProfileEditView(LoginRequiredMixin, UserIsProfileOwnerMixin, UpdateView):
    model = UserModel
    form_class = ProfileUpdateForm
    template_name = 'accounts/profile_edit.html'
    extra_context = {'page_title': 'Update Profile | SoftUni Cup'}

    def get_success_url(self):
        return reverse('accounts:profile', kwargs={'pk': self.object.id})