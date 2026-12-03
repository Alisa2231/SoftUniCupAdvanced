from django import forms

from gallery.models import Photo


class PhotoBaseForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['photo', 'tagged_players', 'tagged_teams', 'game']
        labels = {
            'photo': 'Upload your photo here',
            'tagged_players': 'Tag players in the photo if any',
            'tagged_teams': 'Tag teams in the photo if any',
            'game': 'Was the photo taken at a match?'
        }
        help_texts = {
            'photo': 'Maximum file size: 10 MB.',
        }

class PhotoAddForm(PhotoBaseForm):
    ...

class PhotoUpdateForm(PhotoBaseForm):
    class Meta(PhotoBaseForm.Meta):
        fields = ['tagged_players', 'tagged_teams', 'game']