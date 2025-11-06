from django.urls import path
from . import views

app_name = "doctor"

urlpatterns = [
    path('', views.doctor_dashboard, name="dashboard"),
    path('appointments/', views.appointments_view, name="appointments"),
    path('pet/<int:pet_id>/reports/', views.pet_reports, name="pet_reports"),
    path('pet/<int:pet_id>/add-report/', views.add_report, name="add_report"),
    path('appointment/<int:appointment_id>/complete/', views.complete_appointment, name="complete_appointment"),
]
