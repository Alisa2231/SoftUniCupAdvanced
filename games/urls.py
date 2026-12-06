from django.urls import path, include

from games.views import GamesListView, GameAddView, GameUpdateView, game_finish_view, correct_result_view, \
    GameDeleteView, GameDetailsView, standings_view

app_name = 'games'

urlpatterns = [
    path('', GamesListView.as_view(), name='list'),
    path('add/', GameAddView.as_view(), name='add'),
    path('<slug:slug>/', include([
        path('update/', GameUpdateView.as_view(), name='update'),
        path('finish/', game_finish_view, name='finish'),
        path('correct-result/', correct_result_view, name='correct'),
        path('delete/', GameDeleteView.as_view(), name='delete'),
        path('details/', GameDetailsView.as_view(), name='details'),
    ])),
    path('standings/', standings_view, name='standings'),
]