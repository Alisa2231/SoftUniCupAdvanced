from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from api.serializers import TeamSerializer, GameSerializer
from games.models import Game
from teams.models import Team


class TeamListAPIView(ListAPIView):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    permission_classes = [AllowAny]

class GameListAPIView(ListAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    permission_classes = [AllowAny]