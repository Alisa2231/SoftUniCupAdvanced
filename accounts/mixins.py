from django.contrib.auth.mixins import UserPassesTestMixin


class UserIsProfileOwnerMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.id == self.get_object().id