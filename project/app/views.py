from django.shortcuts import render
from rest_framework import viewsets, status
from .serializers import StudentSerializer
from .models import Student
from rest_framework.permissions import IsAuthenticated 
from auth_app.permissions import IsAdminOrCreate

class StudentViewSet(viewsets.ModelViewSet):
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated, IsAdminOrCreate]

    def get_queryset(self):
        user = self.request.user
        if user.role.upper() == "ADMIN":  
            return Student.objects.all()
        return Student.objects.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)