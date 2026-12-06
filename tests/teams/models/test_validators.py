from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from teams.validators import up_to_current_year


class UpToCurrentYearValidatorTests(TestCase):
    def test_create_a_team_with_established_year_in_the_future__expect_to_raise(self):
        next_year = timezone.now().year + 1

        with self.assertRaises(ValidationError):
            up_to_current_year(next_year)

    def test_create_a_team_with_established_year_being_current_year__expect_success(self):
        current_year = timezone.now().year
        self.assertEqual(up_to_current_year(current_year), None)

    def test_create_a_team_with_established_year_in_the_past__expect_success(self):
        last_year = timezone.now().year - 1
        self.assertEqual(up_to_current_year(last_year), None)