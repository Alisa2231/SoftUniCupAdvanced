from django.contrib.auth import get_user_model
from django.core.validators import FileExtensionValidator
from django.db import models

from common.validators import validate_file_size

UserModel = get_user_model()

class Photo(models.Model):
    photo = models.ImageField(upload_to='gallery/', validators=[validate_file_size])
    tagged_players = models.ManyToManyField('players.Player', related_name='player_photos', blank=True)
    tagged_teams = models.ManyToManyField('teams.Team', related_name='team_photos', blank=True)
    game = models.ForeignKey('games.Game', on_delete=models.SET_NULL, related_name='game_photos', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(UserModel, related_name='user_photos', on_delete=models.SET_NULL, null=True, editable=False)
