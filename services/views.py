from django.shortcuts import render
from services.models import Services

def service_list(request):
    services = Services.objects.all()
    return render(request, 'services/service_list.html', {'services': services})
