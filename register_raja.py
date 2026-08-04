import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attendance_system.settings')
django.setup()

from web_app.models import StudentData, Subject
from django.contrib.auth.models import User

# Ensure Subject exists
subject, _ = Subject.objects.get_or_create(
    name='Data Mining & Machine Learning',
    defaults={'code': 'DM-ML-401'}
)

# Create User
user, _ = User.objects.get_or_create(username='49')
if _:
    user.set_password('49')
    user.save()

# Create Student
student, created = StudentData.objects.update_or_create(
    roll=49,
    defaults={
        'user': user,
        'name': 'Raja Yadav',
        'email': 'rajayada8175013030@gmail.com',
        'course': 'Fourth Year',
        'stream': subject.name,
        'gender': 'Male',
        'year': 4
    }
)

if created:
    print("User created successfully!")
else:
    print("User updated successfully!")
