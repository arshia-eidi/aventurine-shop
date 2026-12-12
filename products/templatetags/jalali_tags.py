from datetime import date, datetime

import jdatetime
from django import template
from django.utils import timezone

register = template.Library()


@register.filter
def to_jalali(value, fmt='%Y/%m/%d'):
    if isinstance(value, datetime):
        if timezone.is_aware(value):
            value = timezone.localtime(value)
        value = value.date()
    if not isinstance(value, date):
        return ''
    return jdatetime.date.fromgregorian(date=value).strftime(fmt)
