from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils import timezone
from django.utils.text import slugify

from common.validators import validate_file_size
from teams.validators import up_to_current_year

UserModel = get_user_model()

class Team(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='teams/logos/', null=True, blank=True, validators=[validate_file_size])
    established_year = models.PositiveIntegerField(validators=[MinValueValidator(1860), up_to_current_year], null=True, blank=True)
    coach_name = models.CharField(max_length=100)
    coach_email = models.EmailField(null=True, blank=True)
    coach_phone_number = models.CharField(null=True, blank=True)
    coach_image = models.ImageField(upload_to='teams/coaches/', null=True, blank=True, validators=[validate_file_size])
    slug = models.SlugField(max_length=100, unique=True, editable=False)
    # points = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(UserModel, on_delete=models.SET_NULL, null=True, editable=False, related_name='owned_teams')

    # games_played = models.PositiveIntegerField(default=0)
    # games_won = models.PositiveIntegerField(default=0)
    # games_drawn = models.PositiveIntegerField(default=0)
    # games_lost = models.PositiveIntegerField(default=0)
    # goals_scored = models.PositiveIntegerField(default=0)
    # goals_received = models.PositiveIntegerField(default=0)
    # goal_difference = models.IntegerField(default=0)
    # points = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['name', 'city'],
                name='unique_team_name_in_city'
            )
        ]

    def save(self, *args, **kwargs):
        self.slug = slugify(f'{self.name}-{self.city}')
        super().save(*args, **kwargs)

    def __str__(self):
        if self.city in self.name:
            return self.name
        return f'{self.name} {self.city}'