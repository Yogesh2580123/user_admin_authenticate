from django.urls import path
from .views import UserAPIView, LoginAPIView

urlpatterns = [
    path("reg/", UserAPIView.as_view(), name="register"),
    path("login/", LoginAPIView.as_view(), name="login"),
]