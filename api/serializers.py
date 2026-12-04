from rest_framework import serializers

from games.models import Game
from teams.models import Team


class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = ['id', 'name', 'city', 'logo', 'established_year', 'coach_name', 'coach_image']

class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = ['id', 'host_team', 'guest_team', 'location', 'date_and_time', 'status', 'goals_host', 'goals_guest']