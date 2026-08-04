import os
import django
import random
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attendance_system.settings')
django.setup()

from web_app.models import StudentData, Subject, AttendanceRecord
from django.contrib.auth.models import User

# Ensure we have at least one student and subject
user, _ = User.objects.get_or_create(username='101')
if _:
    user.set_password('101')
    user.save()

student, _ = StudentData.objects.get_or_create(
    roll=101,
    defaults={
        'user': user,
        'name': 'Dummy Student',
        'email': 'dummy@example.com',
        'course': 'Fall-2022',
        'stream': 'SAD',
        'gender': 'Male',
        'year': 1
    }
)

subject = Subject.objects.first()
if not subject:
    subject = Subject.objects.create(
        code='SAD101',
        name='System Analysis and Design'
    )

# Clear existing records for this student to avoid UNIQUE constraint errors
AttendanceRecord.objects.filter(student=student).delete()

statuses = ['PRESENT', 'ABSENT']
today = date.today()

for i in range(50):
    record_date = today - timedelta(days=i)
    status = random.choices(statuses, weights=[0.8, 0.2])[0] # 80% present
    
    try:
        AttendanceRecord.objects.create(
            student=student,
            subject=subject,
            date=record_date,
            status=status
        )
    except Exception as e:
        print(f"Failed to create record for day {i}: {e}")

# Update total days and present days for the student based on records
total_records = AttendanceRecord.objects.filter(student=student).count()
present_records = AttendanceRecord.objects.filter(student=student, status='PRESENT').count()

student.total_days = total_records
student.present_days = present_records
student.save()

print(f"Successfully added 50 records for {student.name}. Present: {present_records}, Total: {total_records}")
