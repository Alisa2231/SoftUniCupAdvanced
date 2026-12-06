from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.test import TestCase
from django.urls import reverse
from model_bakery import baker

from teams.models import Team

UserModel = get_user_model()

class TeamViewsTests(TestCase):
    def setUp(self):
        self.owner = baker.make(UserModel)
        self.other_owner = baker.make(UserModel)

        self.guests_group = Group.objects.create(name='Guests')
        self.coaches_group = Group.objects.create(name='Coaches')
        self.staff_group = Group.objects.create(name='Staff')

        add_team_permission = Permission.objects.get(
            content_type__app_label='teams',
            codename='add_team',
        )
        change_team_permission = Permission.objects.get(
            content_type__app_label='teams',
            codename='change_team',
        )
        delete_team_permission = Permission.objects.get(
            content_type__app_label='teams',
            codename='delete_team',
        )
        self.coaches_group.permissions.add(add_team_permission, change_team_permission, delete_team_permission)
        self.staff_group.permissions.add(add_team_permission, change_team_permission, delete_team_permission)



    def test_team_creation_requires_login(self):
        response = self.client.get(reverse('teams:add'))

        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('teams:add')}",
            fetch_redirect_response=False,
        )

    def test_team_creation_uses_expected_template_for_authenticated_coaches(self):
        self.owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)

        response = self.client.get(reverse('teams:add'))

        self.assertEqual(200, response.status_code)
        self.assertTemplateUsed(response, 'teams/add_team.html')

    def test_team_creation_forbidden_for_authenticated_guests(self):
        self.owner.groups.add(self.guests_group)
        self.client.force_login(self.owner)

        response = self.client.get(reverse('teams:add'))

        self.assertEqual(403, response.status_code)

    def test_team_creation_successful_for_authenticated_coaches(self):
        self.owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)

        self.assertEqual(0, Team.objects.count())
        response = self.client.post(
            reverse('teams:add'),
            data={
                'name': 'Test name',
                'city': 'Test city',
                'coach_name': 'Test coach',
            }
        )
        self.assertEqual(1, Team.objects.count())

        team = Team.objects.get(name='Test name')
        self.assertEqual('Test city', team.city)
        self.assertEqual('Test coach', team.coach_name)
        self.assertRedirects(response, reverse('teams:details', kwargs={'slug': team.slug}))

    def test_team_creation_assigns_user_as_owner_for_authenticated_coaches(self):
        self.owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)
        response = self.client.post(
            reverse('teams:add'),
            data={
                'name': 'Test name',
                'city': 'Test city',
                'coach_name': 'Test coach',
            }
        )

        team = Team.objects.get(name='Test name')

        self.assertEqual(self.owner, team.owner)

    def test_coach_can_update_own_team(self):
        self.owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)
        team = baker.make(Team, owner=self.owner)
        response = self.client.post(
            reverse('teams:update', kwargs={'slug': team.slug}),
            data={
                'name': team.name,
                'city': team.city,
                'coach_name': 'New coach',
            })

        team.refresh_from_db()

        self.assertEqual(team.coach_name, "New coach")
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('teams:details', kwargs={'slug': team.slug}))

    def test_coach_cannot_update_team_of_another_coach(self):
        self.owner.groups.add(self.coaches_group)
        self.other_owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)
        team = baker.make(Team, owner=self.other_owner)
        original_coach_name = team.coach_name
        response = self.client.post(
            reverse('teams:update', kwargs={'slug': team.slug}),
            data={
                'name': team.name,
                'city': team.city,
                'coach_name': 'New coach',
            })

        team.refresh_from_db()

        self.assertEqual(team.coach_name, original_coach_name)
        self.assertEqual(response.status_code, 403)

    def test_coach_can_delete_own_team(self):
        self.owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)
        team = baker.make(Team, owner=self.owner)
        response = self.client.post(
            reverse('teams:delete', kwargs={'slug': team.slug}),
        )

        with self.assertRaises(Team.DoesNotExist):
            team.refresh_from_db()

        self.assertEqual(response.status_code, 302)

    def test_coach_cannot_delete_team_of_another_coach(self):
        self.owner.groups.add(self.coaches_group)
        self.other_owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)
        team = baker.make(Team, owner=self.other_owner)
        response = self.client.post(
            reverse('teams:delete', kwargs={'slug': team.slug}),
        )

        self.assertTrue(Team.objects.filter(id=team.id).exists())
        self.assertEqual(response.status_code, 403)

    def test_staff_can_update_team_of_another_user(self):
        self.owner.groups.add(self.staff_group)
        self.other_owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)
        team = baker.make(Team, owner=self.other_owner)
        response = self.client.post(
            reverse('teams:update', kwargs={'slug': team.slug}),
            data={
                'name': team.name,
                'city': team.city,
                'coach_name': 'New coach',
            })

        team.refresh_from_db()

        self.assertEqual(team.coach_name, "New coach")
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('teams:details', kwargs={'slug': team.slug}))

    def test_staff_can_delete_team_of_another_user(self):
        self.owner.groups.add(self.staff_group)
        self.other_owner.groups.add(self.coaches_group)
        self.client.force_login(self.owner)
        team = baker.make(Team, owner=self.other_owner)
        response = self.client.post(
            reverse('teams:delete', kwargs={'slug': team.slug}),
        )

        with self.assertRaises(Team.DoesNotExist):
            team.refresh_from_db()

        self.assertEqual(response.status_code, 302)