# courses/views.py
from rest_framework import viewsets
from django.contrib.auth import get_user_model
from .models import Course, Enrollment
from .serializers import UserSerializer, CourseSerializer, EnrollmentSerializer

# Custom User model
User = get_user_model()

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
