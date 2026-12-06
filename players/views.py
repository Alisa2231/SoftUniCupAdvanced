from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView

from common.mixins import UserIsTeamOwnerMixin
from players.forms import PlayerAddForm, PlayerUpdateForm
from players.models import Player
from teams.models import Team


class PlayerAddView(LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin, CreateView):
    model = Player
    form_class = PlayerAddForm
    template_name = 'players/add_player.html'
    permission_required = 'players.add_player'

    def get_team(self):
        return get_object_or_404(
            Team, slug=self.kwargs['team_slug']
        )

    def test_func(self):
        user = self.request.user

        return (
                user.is_superuser
                or user.groups.filter(name='Staff').exists()
                or user.pk == self.get_team().owner_id
        )

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['team'] = self.get_team()
        return kwargs

    def form_valid(self, form):
        form.instance.team = self.get_team()
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        team = self.get_team()
        context['team'] = team
        context['page_title'] = (
            f'Add Player to {team.name} | SoftUni Cup'
        )
        return context

    def get_success_url(self):
        return reverse(
            'teams:details',
            kwargs={'slug': self.kwargs['team_slug']}
        )


class PlayerUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UserIsTeamOwnerMixin, UpdateView):
    model = Player
    form_class = PlayerUpdateForm
    template_name = 'players/update_player.html'
    context_object_name = 'player'
    permission_required = 'players.change_player'

    def get_queryset(self):
        return Player.objects.filter(team__slug=self.kwargs['team_slug']).select_related('team')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['team'] = self.object.team
        return kwargs


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['team'] = self.object.team
        context['page_title'] = f"Update Player {self.object.first_name} {self.object.last_name} | SoftUni Cup"
        return context

    def get_success_url(self):
        return reverse('players:details', kwargs={'team_slug': self.object.team.slug, 'pk': self.object.pk})


class PlayerDeleteView(LoginRequiredMixin, PermissionRequiredMixin, UserIsTeamOwnerMixin, DeleteView):
    model = Player
    context_object_name = 'player'
    permission_required = 'players.delete_player'
    template_name = 'players/delete_player.html'

    def get_queryset(self):
        return Player.objects.filter(team__slug=self.kwargs['team_slug']).select_related('team')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['team'] = self.object.team
        context['page_title'] = f"Delete Player {self.object.first_name} {self.object.last_name} | SoftUni Cup"
        return context

    def get_success_url(self):
        return reverse('teams:details', kwargs={'slug': self.object.team.slug})


class PlayerDetailsView(DetailView):
    model = Player
    context_object_name = 'player'
    template_name = 'players/player_details.html'

    def get_queryset(self):
        return Player.objects.filter(team__slug=self.kwargs['team_slug']).select_related('team')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['team'] = self.object.team
        context['page_title'] = f'Player Details for {self.object.first_name} {self.object.last_name} | SoftUni Cup'
        return context
