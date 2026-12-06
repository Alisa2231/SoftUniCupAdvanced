from django import template

register = template.Library()

@register.filter(name='goal_difference')
def goal_difference(value):
    if value > 0:
        return f'+{value}'
    return str(value)