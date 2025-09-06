from django.db import models
from django.contrib.auth.models import AbstractUser
ROLES = [
    ("USER", "USER"),
    ('ADMIN', "ADMIN")
]

class User(AbstractUser):
    role = models.CharField(max_length=100, choices=ROLES, default='USER')



