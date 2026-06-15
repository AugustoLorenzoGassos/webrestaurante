from django import template
from services.models import Services

register = template.Library()
@register.simple_tag

def get_page_list():
    service_list = Services.objects.all()
    return service_list
