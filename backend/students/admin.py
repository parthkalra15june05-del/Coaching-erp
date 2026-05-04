from django.contrib import admin
from .models import Student  # import your model

admin.site.register(Student)  # register it so it shows in admin