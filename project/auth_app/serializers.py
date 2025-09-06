from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    role = serializers.CharField(read_only=True)
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ["username", "email", "password", "confirm_password", "role"]
    

    def create(self, validated_data):
        validated_data.pop("confirm_password")
        role = validated_data.get("role", "USER").upper()
        validated_data["role"] = role
        user = User.objects.create_user(**validated_data)
        return user

    def validate(self, data):
        if data["password"] != data["confirm_password"]:
            raise serializers.ValidationError("do not match the password")
        return data
    

class Loginserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password"]