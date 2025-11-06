from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.exceptions import ValidationError

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('pet_owner', 'Pet Owner'),
        ('medical','Medical')
    )

    company = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='pet_owner')

    head = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subordinates'
    )

    def clean(self):
        # Admin should not have a head
        if self.role == 'admin' and self.head is not None:
            raise ValidationError("Admin cannot have a head.")

        # Doctor must have an admin as head
        if self.role == 'doctor':
            if not self.head or self.head.role != 'admin':
                raise ValidationError("Doctor must be assigned under an Admin.")

        # Pet Owner must have a doctor as head
        if self.role == 'pet_owner':
            if not self.head or self.head.role != 'doctor':
                raise ValidationError("Pet Owner must be assigned under a Doctor.")

        # Medical Store must have a doctor as head
        if self.role == 'medical_store':
            if not self.head or self.head.role != 'doctor':
                raise ValidationError("Medical Store must be assigned under a Doctor.")


    def __str__(self):
        return self.username
