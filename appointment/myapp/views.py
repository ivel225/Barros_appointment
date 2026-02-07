from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView, TemplateView
from django.urls import reverse_lazy
from .models import Patient, Doctor, Appointment

# PATIENT
class PatientListView(ListView):
    model = Patient

class PatientDetailView(DetailView):
    model = Patient

class PatientCreateView(CreateView):
    model = Patient
    fields = "__all__"
    success_url = reverse_lazy("patient_list")
    template_name = "myapp/form.html"

class PatientUpdateView(UpdateView):
    model = Patient
    fields = "__all__"
    success_url = reverse_lazy("patient_list")
    template_name = "myapp/form.html"

class PatientDeleteView(DeleteView):
    model = Patient
    success_url = reverse_lazy("patient_list")
    template_name = "myapp/confirm_delete.html"


# DOCTOR
class DoctorListView(ListView):
    model = Doctor

class DoctorDetailView(DetailView):
    model = Doctor

class DoctorCreateView(CreateView):
    model = Doctor
    fields = "__all__"
    success_url = reverse_lazy("doctor_list")
    template_name = "myapp/form.html"

class DoctorUpdateView(UpdateView):
    model = Doctor
    fields = "__all__"
    success_url = reverse_lazy("doctor_list")
    template_name = "myapp/form.html"

class DoctorDeleteView(DeleteView):
    model = Doctor
    success_url = reverse_lazy("doctor_list")
    template_name = "myapp/confirm_delete.html"


# APPOINTMENT
class AppointmentListView(ListView):
    model = Appointment

class AppointmentDetailView(DetailView):
    model = Appointment

class AppointmentCreateView(CreateView):
    model = Appointment
    fields = "__all__"
    success_url = reverse_lazy("appointment_list")
    template_name = "myapp/form.html"

class AppointmentUpdateView(UpdateView):
    model = Appointment
    fields = "__all__"
    success_url = reverse_lazy("appointment_list")
    template_name = "myapp/form.html"

class AppointmentDeleteView(DeleteView):
    model = Appointment
    success_url = reverse_lazy("appointment_list")
    template_name = "myapp/confirm_delete.html"


# HELP
class HelpView(TemplateView):
    template_name = "myapp/help.html"
