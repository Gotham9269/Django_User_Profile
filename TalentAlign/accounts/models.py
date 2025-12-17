from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('manager', 'Manager'),
        ('trainee', 'Trainee'),
        ('ta','TA')
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='trainee')

    def __str__(self):
        return self.username
