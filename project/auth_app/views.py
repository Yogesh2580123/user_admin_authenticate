from django.shortcuts import render, get_object_or_404
from rest_framework.generics import CreateAPIView
from .serializers import UserSerializer, Loginserializer
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from app.serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework import status
from app.models import Student

class UserAPIView(CreateAPIView):
    serializer_class = UserSerializer
    
class LoginAPIView(APIView):
    serializer_class = Loginserializer

    def post(self, request, *args, **kwargs):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)

        if user is not None:
            refresh = RefreshToken.for_user(user)
            if user.role.upper() == "ADMIN":
                students = Student.objects.all()
            else:
                students = Student.objects.filter(user=user)
            stu_serializer = StudentSerializer(students, many=True)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "username": user.username,
                "user": stu_serializer.data
            })
        else:
            return Response({"details": "Invalid Credential"}, status=status.HTTP_401_UNAUTHORIZED)







