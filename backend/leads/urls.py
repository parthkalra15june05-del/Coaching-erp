from django.urls import path
from . import views

urlpatterns = [
    path('', views.leads_dashboard, name="leads_dashboard"),
]