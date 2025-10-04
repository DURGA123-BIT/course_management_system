from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, CourseViewSet, EnrollmentViewSet

# -----------------------------
# Router setup
# -----------------------------
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')

# -----------------------------
# URL Patterns
# -----------------------------
urlpatterns = [
    path('', include(router.urls)),
]
