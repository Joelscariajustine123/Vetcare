from django.db import models
from accounts.models import User

class Appointment(models.Model):
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_appointments')
    pet_owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owner_appointments')
    pet_name = models.CharField(max_length=50)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return f"{self.pet_name} - {self.pet_owner.username} → Dr. {self.doctor.username}"
