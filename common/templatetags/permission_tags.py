from django import template

register = template.Library()

@register.simple_tag
def can_manage(user, owner):
    return (
        user.is_authenticated
        and (
            user.is_superuser
            or user.groups.filter(name='Staff').exists()
            or user == owner
        )
    )