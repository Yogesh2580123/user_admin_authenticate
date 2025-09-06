from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'email', 'phone_no', 'user', 'created_at')
    search_fields = ('name', 'email', 'user__username')
    list_filter = ('created_at', 'updated_at')
