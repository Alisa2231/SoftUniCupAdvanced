from django.contrib.auth.mixins import UserPassesTestMixin


class ObjectOwnerMixin(UserPassesTestMixin):
    def test_func(self):
        user = self.request.user

        return (
                user.is_superuser
                or user.groups.filter(name='Staff').exists()
                or user.pk == self.get_object().owner_id
        )

# class UserIsTeamOwnerMixin(UserPassesTestMixin):
#     def test_func(self):
#         user = self.request.user
#
#         return (
#                 user.is_superuser
#                 or user.groups.filter(name='Staff').exists()
#                 or user.pk == self.get_object().team.owner_id
#         )