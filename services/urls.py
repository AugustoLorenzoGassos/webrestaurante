from django.urls import path
from services import views

services_urlspatterns = ([
    path('', views.service_list, name='services'),
], 'services')
