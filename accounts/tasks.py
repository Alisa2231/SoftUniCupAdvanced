from celery import shared_task
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail

UserModel = get_user_model()

@shared_task(name='send_welcome_email')
def send_welcome_email(user_id):
    user = UserModel.objects.get(id=user_id)
    message_content = (
        f"Hello, {user.first_name}!\n\n"
        "Welcome to the SoftUni Cup football community!\n\n"
        "Your account has been successfully created. "
        "You can now explore participating teams, follow match results, "
        "check the tournament standings and share your favourite "
        "football moments in our gallery.\n\n"
        "We're happy to have you on board!\n\n"
        "Best regards,\n"
        "The SoftUni Cup Team"
    )
    send_mail(
        subject='Welcome to SoftUni Cup!',
        message=message_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )