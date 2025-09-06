from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import FileExtensionValidator
from auth_app.models import User
from django.conf import settings

class Student(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student",  null=True, blank=True)  
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.TextField()
    email = models.EmailField()
    phone_no = PhoneNumberField(region="IN")
    files = models.FileField(upload_to='files/', validators=[FileExtensionValidator(allowed_extensions=["pdf"])])
    image = models.ImageField(upload_to='images/', validators=[FileExtensionValidator(allowed_extensions=["png", "jpeg", "jpg", "img"])])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)