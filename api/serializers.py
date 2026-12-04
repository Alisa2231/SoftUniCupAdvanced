from rest_framework import serializers

from gallery.models import Photo
from games.models import Game
from players.models import Player
from teams.models import Team


class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = ['id', 'name', 'city', 'logo', 'established_year', 'coach_name', 'coach_image']

class GameSerializer(serializers.ModelSerializer):
    host_team = TeamSerializer(read_only=True)
    guest_team = TeamSerializer(read_only=True)

    class Meta:
        model = Game
        fields = ['id', 'slug', 'host_team', 'guest_team', 'location', 'date_and_time', 'status', 'goals_host', 'goals_guest']

class StandingsSerializer(serializers.Serializer):
    ...

class PlayerSerializer(serializers.ModelSerializer):
    team = TeamSerializer(read_only=True)

    class Meta:
        model = Player
        fields = ['id', 'first_name', 'last_name', 'image', 'shirt_number', 'main_position', 'team']

class PhotoSerializer(serializers.ModelSerializer):
    tagged_players = PlayerSerializer(many=True, read_only=True)
    tagged_teams = TeamSerializer(many=True, read_only=True)
    game = GameSerializer(read_only=True)

    class Meta:
        model = Photo
        fields = ['id', 'photo', 'tagged_players', 'tagged_teams', 'game']