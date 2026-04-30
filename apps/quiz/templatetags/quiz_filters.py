from django import template

register = template.Library()

@register.filter
def chr_filter(value):
    """Convert integer to character"""
    try:
        return chr(int(value))
    except (ValueError, TypeError):
        return ''

@register.filter
def get_letter(value):
    """Get letter A, B, C, D for choice numbers 1, 2, 3, 4"""
    try:
        return chr(64 + int(value))  # A=65, B=66, etc.
    except (ValueError, TypeError):
        return ''