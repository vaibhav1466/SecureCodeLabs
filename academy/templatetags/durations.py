from django import template

register = template.Library()


@register.filter
def duration(minutes):
    hours, rest = divmod(minutes, 60)
    return " ".join(
        part
        for part in (
            f"{hours}h" if hours else "",
            f"{rest}m" if rest or not hours else "",
        )
        if part
    )
