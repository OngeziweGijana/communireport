from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_reports, name='my_reports'),
]