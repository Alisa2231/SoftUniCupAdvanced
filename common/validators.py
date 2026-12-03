from django.core.exceptions import ValidationError

def validate_file_size(value):
    if value.size > 10 * 1024 * 1024:
        raise ValidationError("Your photo is too large. Please upload an image no larger than 10 MB.")