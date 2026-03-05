from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/<int:pk>/', views.doctor_detail, name='doctor_detail'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    path('profile/', views.patient_profile, name='patient_profile'),
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/<int:pk>/', views.patient_detail, name='patient_detail'),
    path('appointments/<int:pk>/update/', views.update_appointment, name='update_appointment'),
    path('patients/<int:patient_pk>/add-record/', views.add_medical_record, name='add_medical_record'),
]
