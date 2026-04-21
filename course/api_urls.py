from django.urls import path
from .api_views import CourseAPIView

urlpatterns = [
    path('', CourseAPIView.as_view(), name='course-api-list'),
    path('<int:pk>/', CourseAPIView.as_view(), name='course-api-detail'),
]
