import os
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'airtel_project.settings')
django.setup()

User = get_user_model()
username = 'admin'
phone_number = 'admin'
password = 'admin123'

if not User.objects.filter(phone_number=phone_number).exists():
    User.objects.create_superuser(username=username, phone_number=phone_number, password=password)
    print(f"Superuser '{username}' created successfully.")
else:
    print(f"Superuser '{username}' already exists.")
