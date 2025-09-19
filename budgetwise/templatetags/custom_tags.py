from datetime import datetime
from django import template
from decimal import Decimal

register = template.Library()


@register.filter
def get_item(dictionary, key):
    return dictionary.get(key)


@register.filter
def month_year_format(value):
    """
    Convert 'YYYY-MM' string to 'Month YYYY'
    """
    try:
        date_obj = datetime.strptime(value + "-01", "%Y-%m-%d")
        return date_obj.strftime("%B %Y")
    except:
        return value  # fallback


# In custom_tags.py
@register.filter
def profit_loss_color(number):
    try:
        return "text-green-600" if Decimal(number) >= 0 else "text-red-600"
    except:
        return "text-gray-500"



@register.filter
def profit_loss_name(number):
    try:
        return "Profit" if Decimal(number) >= 0 else "Loss"
    except :
        return "Unknown"
