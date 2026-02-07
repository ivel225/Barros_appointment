from django.urls import path
from . import views

urlpatterns = [
    
    path("help/", views.HelpView.as_view(), name="help"),

    
    path("patients/", views.PatientListView.as_view(), name="patient_list"),
    path("patients/create/", views.PatientCreateView.as_view(), name="patient_create"),
    path("patients/<int:pk>/", views.PatientDetailView.as_view(), name="patient_detail"),
    path("patients/<int:pk>/edit/", views.PatientUpdateView.as_view(), name="patient_update"),
    path("patients/<int:pk>/delete/", views.PatientDeleteView.as_view(), name="patient_delete"),

    
    path("doctors/", views.DoctorListView.as_view(), name="doctor_list"),
    path("doctors/create/", views.DoctorCreateView.as_view(), name="doctor_create"),
    path("doctors/<int:pk>/", views.DoctorDetailView.as_view(), name="doctor_detail"),
    path("doctors/<int:pk>/edit/", views.DoctorUpdateView.as_view(), name="doctor_update"),
    path("doctors/<int:pk>/delete/", views.DoctorDeleteView.as_view(), name="doctor_delete"),

    
    path("appointments/", views.AppointmentListView.as_view(), name="appointment_list"),
    path("appointments/create/", views.AppointmentCreateView.as_view(), name="appointment_create"),
    path("appointments/<int:pk>/", views.AppointmentDetailView.as_view(), name="appointment_detail"),
    path("appointments/<int:pk>/edit/", views.AppointmentUpdateView.as_view(), name="appointment_update"),
    path("appointments/<int:pk>/delete/", views.AppointmentDeleteView.as_view(), name="appointment_delete"),

    path("", views.HelpView.as_view(), name="home"),
    path("help/", views.HelpView.as_view(), name="help"),

]
