from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from .models import Doctor, Patient, Appointment, Department, MedicalRecord
from .forms import AppointmentForm, PatientForm, MedicalRecordForm


def home(request):
    doctors = Doctor.objects.filter(is_active=True)[:4]
    departments = Department.objects.all()
    total_doctors = Doctor.objects.filter(is_active=True).count()
    total_patients = Patient.objects.count()
    total_appointments = Appointment.objects.count()
    return render(request, 'hospital/home.html', {
        'doctors': doctors,
        'departments': departments,
        'total_doctors': total_doctors,
        'total_patients': total_patients,
        'total_appointments': total_appointments,
    })


def doctor_list(request):
    department_id = request.GET.get('department')
    doctors = Doctor.objects.filter(is_active=True)
    if department_id:
        doctors = doctors.filter(department_id=department_id)
    departments = Department.objects.all()
    return render(request, 'hospital/doctor_list.html', {'doctors': doctors, 'departments': departments})


def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    return render(request, 'hospital/doctor_detail.html', {'doctor': doctor})


@login_required
def dashboard(request):
    if request.user.is_staff:
        appointments = Appointment.objects.select_related('patient', 'doctor').all()[:10]
        patients = Patient.objects.all()[:10]
        doctors = Doctor.objects.filter(is_active=True)
        pending = Appointment.objects.filter(status='pending').count()
        confirmed = Appointment.objects.filter(status='confirmed').count()
        completed = Appointment.objects.filter(status='completed').count()
        return render(request, 'hospital/admin_dashboard.html', {
            'appointments': appointments,
            'patients': patients,
            'doctors': doctors,
            'pending': pending,
            'confirmed': confirmed,
            'completed': completed,
            'total_patients': Patient.objects.count(),
            'total_doctors': Doctor.objects.filter(is_active=True).count(),
        })
    else:
        try:
            patient = Patient.objects.get(user=request.user)
            appointments = Appointment.objects.filter(patient=patient).select_related('doctor')
            records = MedicalRecord.objects.filter(patient=patient).select_related('doctor')
            return render(request, 'hospital/patient_dashboard.html', {
                'patient': patient,
                'appointments': appointments,
                'records': records,
            })
        except Patient.DoesNotExist:
            return render(request, 'hospital/patient_dashboard.html', {'patient': None})


@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            try:
                appointment.patient = Patient.objects.get(user=request.user)
            except Patient.DoesNotExist:
                messages.error(request, 'Please complete your patient profile first.')
                return redirect('patient_profile')
            appointment.save()
            messages.success(request, 'Appointment booked successfully!')
            return redirect('dashboard')
    else:
        form = AppointmentForm()
    return render(request, 'hospital/book_appointment.html', {'form': form})


@login_required
def patient_profile(request):
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        patient = None

    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            p = form.save(commit=False)
            p.user = request.user
            p.save()
            messages.success(request, 'Profile saved successfully!')
            return redirect('dashboard')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'hospital/patient_profile.html', {'form': form, 'patient': patient})


@login_required
def patient_list(request):
    if not request.user.is_staff:
        return redirect('dashboard')
    query = request.GET.get('q', '')
    patients = Patient.objects.all()
    if query:
        patients = patients.filter(Q(name__icontains=query) | Q(email__icontains=query))
    return render(request, 'hospital/patient_list.html', {'patients': patients, 'query': query})


@login_required
def patient_detail(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    patient = get_object_or_404(Patient, pk=pk)
    appointments = Appointment.objects.filter(patient=patient).select_related('doctor')
    records = MedicalRecord.objects.filter(patient=patient).select_related('doctor')
    return render(request, 'hospital/patient_detail.html', {
        'patient': patient, 'appointments': appointments, 'records': records
    })


@login_required
def update_appointment(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        status = request.POST.get('status')
        notes = request.POST.get('notes', '')
        appointment.status = status
        appointment.notes = notes
        appointment.save()
        messages.success(request, 'Appointment updated!')
    return redirect('dashboard')


@login_required
def add_medical_record(request, patient_pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    patient = get_object_or_404(Patient, pk=patient_pk)
    if request.method == 'POST':
        form = MedicalRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.patient = patient
            record.save()
            messages.success(request, 'Medical record added!')
            return redirect('patient_detail', pk=patient_pk)
    else:
        form = MedicalRecordForm()
    return render(request, 'hospital/add_record.html', {'form': form, 'patient': patient})
