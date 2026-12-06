from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.utils.text import slugify
from model_bakery import baker

from teams.models import Team

UserModel = get_user_model()

class TeamModelTests(TestCase):
    def setUp(self):
        self.user = baker.make(UserModel)
        self.team = baker.prepare(Team, owner=self.user)

    def test_established_year_must_be_greater_than_or_equal_to_1860(self):
        self.team.established_year = 1859

        with self.assertRaises(ValidationError) as error:
            self.team.full_clean()

        self.assertIn('established_year', error.exception.message_dict)

    # def test_coach_email_allows_blank_field(self):
    #     self.team.coach_email = None
    #     self.team.full_clean()

    def test_creates_correct_slug_field(self):
        slug = slugify(f'{self.team.name}-{self.team.city}')
        self.team.save()

        self.assertEqual(self.team.slug, slug)

    def test_create_a_team_with_non_unique_team_name_in_city__expect_to_raise(self):
        other_team = baker.prepare(Team, owner=self.user, name=self.team.name, city=self.team.city)
        self.team.save()

        with self.assertRaises(ValidationError) as error:
            other_team.full_clean()

        self.assertEqual('unique_together', error.exception.error_dict['__all__'][0].code)

    def test_upload_an_image_greater_than_10_MB__expect_to_raise(self):
        self.team.coach_image = SimpleUploadedFile("large.png", b"a" * (10 * 1024 * 1024 + 1), content_type='image/jpeg')

        with self.assertRaises(ValidationError) as error:
            self.team.full_clean()

        self.assertIn('coach_image', error.exception.message_dict)