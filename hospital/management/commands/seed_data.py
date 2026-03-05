from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from hospital.models import Department, Doctor, Patient
from datetime import date


class Command(BaseCommand):
    help = 'Seed database with sample data'

    def handle(self, *args, **kwargs):
        # Create departments
        depts = [
            ('Cardiology', '❤️', 'Heart and cardiovascular care'),
            ('Neurology', '🧠', 'Brain and nervous system'),
            ('Pediatrics', '👶', 'Children health care'),
            ('Orthopedics', '🦴', 'Bone and joint care'),
            ('Oncology', '🎗️', 'Cancer treatment'),
            ('Emergency', '🚨', '24/7 emergency care'),
        ]
        for name, icon, desc in depts:
            Department.objects.get_or_create(name=name, defaults={'icon': icon, 'description': desc})
        self.stdout.write(self.style.SUCCESS('Departments created'))

        # Create doctors
        cardio = Department.objects.get(name='Cardiology')
        neuro = Department.objects.get(name='Neurology')
        peds = Department.objects.get(name='Pediatrics')

        doctors = [
            ('Sarah Johnson', cardio, 'Cardiologist', 'MD, FACC', 15, 'Specialist in heart disease and cardiac surgery.'),
            ('Michael Chen', neuro, 'Neurologist', 'MD, PhD', 12, 'Expert in neurological disorders and brain health.'),
            ('Emily Williams', peds, 'Pediatrician', 'MD, FAAP', 8, 'Dedicated to children from newborn to teenage years.'),
            ('David Martinez', Department.objects.get(name='Orthopedics'), 'Orthopedic Surgeon', 'MD, FAAOS', 20, 'Specializes in joint replacement and sports injuries.'),
        ]
        for name, dept, spec, qual, exp, bio in doctors:
            Doctor.objects.get_or_create(name=name, defaults={
                'department': dept, 'specialization': spec,
                'qualification': qual, 'experience_years': exp, 'bio': bio,
                'email': f"{name.split()[0].lower()}@medicare.com", 'phone': '+1-555-0100',
            })
        self.stdout.write(self.style.SUCCESS('Doctors created'))

        # Create admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@medicare.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Admin user: admin / admin123'))

        self.stdout.write(self.style.SUCCESS('✅ Sample data seeded successfully!'))
