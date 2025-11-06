# doctor/models.py
from django.db import models
from accounts.models import User

class Pet(models.Model):
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE,
        limit_choices_to={'role': 'pet_owner'},
        related_name="pets"
    )
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=50)
    breed = models.CharField(max_length=100, blank=True, null=True)
    age = models.PositiveIntegerField(blank=True, null=True)
    photo = models.ImageField(upload_to='pets/', blank=True, null=True)  # optional

    def __str__(self):
        return f"{self.name} ({self.owner.username})"


class MedicalReport(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="reports")
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'doctor'})
    diagnosis = models.TextField()
    treatment = models.TextField(blank=True, null=True)     # new (optional)
    notes = models.TextField(blank=True, null=True)         # new (optional)
    report_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.pet.name} - {self.doctor.username} ({self.report_date})"
