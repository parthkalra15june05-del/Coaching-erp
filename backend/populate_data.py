import os
import django
import random
from datetime import timedelta
from django.utils import timezone

# setup django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from leads.models import Lead

names = [
    "Rahul Sharma", "Priya Verma", "Amit Patel", "Sneha Gupta",
    "Arjun Singh", "Neha Jain", "Rohit Mishra", "Pooja Yadav",
    "Karan Mehta", "Anjali Saxena"
]

courses = ["JEE", "Boards", "JEE + Boards"]

statuses = ["new", "contacted", "followup", "converted", "lost"]

def random_phone():
    return "9" + "".join([str(random.randint(0,9)) for _ in range(9)])

def random_email(name):
    base = name.split()[0].lower()
    return f"{base}{random.randint(1,999)}@gmail.com"

# 🔥 create leads
for i in range(50):

    name = random.choice(names)

    Lead.objects.create(
        name=name,
        phone=random_phone(),
        email=random_email(name),
        interested_in=random.choice(courses),
        status=random.choice(statuses),
        enquiry_date=timezone.now().date() - timedelta(days=random.randint(0,60)),
        notes="Auto generated lead"
    )

print("✅ Leads populated successfully!")