from django.urls import path, include

from players.views import PlayerAddView, player_edit_view, player_delete_view, player_details_view

app_name = 'players'

urlpatterns = [
    path('<slug:team_slug>/', include([
        path('add/', PlayerAddView.as_view(), name='add'),
        path('<int:pk>/', include([
            path('update/', player_edit_view, name='update'),
            path('delete/', player_delete_view, name='delete'),
            path('details/', player_details_view, name='details'),
        ]))
    ]))
]