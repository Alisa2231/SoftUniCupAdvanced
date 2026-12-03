from django.contrib.auth.views import LogoutView
from django.urls import path, include

from accounts.views import SoftUniLoginView, RegistrationView, ProfileView, ProfileEditView

app_name = 'accounts'

urlpatterns = [
    path('login/', SoftUniLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('registration/', RegistrationView.as_view(), name='registration'),
    path('<int:pk>/', include([
        path('profile/', ProfileView.as_view(), name='profile'),
        path('edit-profile/', ProfileEditView.as_view(), name='update_profile'),
    ])),
]