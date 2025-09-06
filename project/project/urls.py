from rest_framework.routers import DefaultRouter
from django.contrib import admin
from django.urls import path, include
from app.views import StudentViewSet

router = DefaultRouter()
router.register("user", StudentViewSet, basename="student")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include(router.urls)),
    path('auth/', include("auth_app.urls")),
]
