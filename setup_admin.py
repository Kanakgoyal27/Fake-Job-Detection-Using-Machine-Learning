import os
import secrets
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'webscraping.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
if User.objects.filter(username='admin').exists():
    print('Account admin already exists; password unchanged.')
else:
    password = secrets.token_urlsafe(18)
    User.objects.create_superuser(username='admin', email='', password=password)
    print('\nAdministrator account created. Save these credentials securely.')
    print('Username: admin')
    print('Password: ' + password + '\n')
