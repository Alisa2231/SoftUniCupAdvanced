from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from api.serializers import TeamSerializer, GameSerializer, PlayerSerializer, PhotoSerializer
from gallery.models import Photo
from games.models import Game
from players.models import Player
from teams.models import Team


class TeamListAPIView(ListAPIView):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    permission_classes = [AllowAny]

class GameListAPIView(ListAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    permission_classes = [AllowAny]

class PlayerListAPIView(ListAPIView):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer
    permission_classes = [AllowAny]

class PhotoListAPIView(ListAPIView):
    queryset = Photo.objects.all()
    serializer_class = PhotoSerializer
    permission_classes = [AllowAny]