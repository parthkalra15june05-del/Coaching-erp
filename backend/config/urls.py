from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')),       # Dashboard at root '/'
    path('students/', include('students.urls')),
    path('fees/', include('fees.urls')),
    path('expenses/', include('expenses.urls')),
    path("leads/", include("leads.urls")),
]