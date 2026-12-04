from django.urls import path

from api.views import TeamListAPIView, GameListAPIView, PlayerListAPIView, PhotoListAPIView

app_name = 'api'

urlpatterns = [
    path('teams/', TeamListAPIView.as_view(), name='teams'),
    path('games/', GameListAPIView.as_view(), name='games'),
    path('players/', PlayerListAPIView.as_view(), name='players'),
    path('photos/', PhotoListAPIView.as_view(), name='photos'),
]