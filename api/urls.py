from django.urls import path

from api.views import TeamListAPIView, GameListAPIView

app_name = 'api'

urlpatterns = [
    path('teams/', TeamListAPIView.as_view(), name='teams'),
    path('games/', GameListAPIView.as_view(), name='games'),
]