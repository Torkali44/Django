from django.urls import path
from .manual_api import TraineeManualAPI

urlpatterns = [
    path('', TraineeManualAPI.as_view(), name='manual-trainee-list'),
    path('<int:pk>/', TraineeManualAPI.as_view(), name='manual-trainee-detail'),
]
