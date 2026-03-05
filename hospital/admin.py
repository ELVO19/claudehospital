from django.contrib import admin
from .models import Department, Doctor, Patient, Appointment, MedicalRecord

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'specialization', 'experience_years', 'is_active']
    list_filter = ['department', 'is_active']
    search_fields = ['name', 'specialization']

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'gender', 'blood_group', 'phone', 'created_at']
    search_fields = ['name', 'email', 'phone']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'appointment_date', 'appointment_time', 'status']
    list_filter = ['status', 'appointment_date']
    search_fields = ['patient__name', 'doctor__name']

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'date', 'follow_up_date']
    search_fields = ['patient__name', 'doctor__name']
