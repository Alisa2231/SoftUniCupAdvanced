from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView

# from common.mixins import UserIsTeamOwnerMixin
from players.forms import PlayerAddForm, PlayerUpdateForm
from players.models import Player
from teams.models import Team


# def player_add_view(request, team_slug):
#     team = get_object_or_404(Team, slug=team_slug)
#
#     if request.method == 'POST':
#         form = PlayerAddForm(request.POST, request.FILES, team=team)
#         if form.is_valid():
#             player = form.save(commit=False)
#             player.team = team
#             player.save()
#             return redirect('teams:details', slug=team_slug)
#     else:
#         form = PlayerAddForm(team=team)
#
#     context = {'form': form, 'team': team, 'page_title': f'Add Player to {team.name} | SoftUni Cup'}
#     return render(request, 'players/add_player.html', context)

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

@login_required
@permission_required('players.change_player', raise_exception=True)
def player_edit_view(request, team_slug, pk):
    team = get_object_or_404(Team, slug=team_slug)
    player = get_object_or_404(Player, team=team, pk=pk)

    user = request.user
    if not (user.is_superuser or user.groups.filter(name='Staff').exists() or user.pk == team.owner_id):
        raise PermissionDenied

    if request.method == 'POST':
        form = PlayerUpdateForm(request.POST, request.FILES, instance=player, team=team)
        if form.is_valid():
            form.save()
            return redirect('players:details', team_slug=team_slug, pk=pk)
    else:
        form = PlayerUpdateForm(instance=player, team=team)

    context = {'form': form, 'team': team, 'player': player, 'page_title': f'Update Player {player.first_name} {player.last_name} | SoftUni Cup'}
    return render(request, 'players/update_player.html', context)

@login_required
@permission_required('players.delete_player', raise_exception=True)
def player_delete_view(request, team_slug, pk):
    team = get_object_or_404(Team, slug=team_slug)
    player = get_object_or_404(Player, team=team, pk=pk)

    user = request.user
    if not (user.is_superuser or user.groups.filter(name='Staff').exists() or user.pk == team.owner_id):
        raise PermissionDenied

    if request.method == 'POST':
        player.delete()
        return redirect('teams:details', slug=team_slug)

    context = {'team': team, 'player': player, 'page_title': f'Delete Player {player.first_name} {player.last_name} | SoftUni Cup'}
    return render(request, 'players/delete_player.html', context)

def player_details_view(request, team_slug, pk):
    team = get_object_or_404(Team, slug=team_slug)
    player = get_object_or_404(Player, team=team, pk=pk)

    context = {'team': team, 'player': player, 'page_title': f'Player Details for {player.first_name} {player.last_name} | SoftUni Cup'}
    return render(request, 'players/player_details.html', context)