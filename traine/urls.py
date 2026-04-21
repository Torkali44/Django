from django.urls import path

from . import views

app_name = 'traine'

urlpatterns = [
    path('', views.trainee_list, name='trainee_list'),
    path('add/', views.TraineeCreateView.as_view(), name='trainee_add'),
    path('<int:pk>/', views.trainee_detail, name='trainee_detail'),
    path('<int:pk>/edit/', views.TraineeUpdateView.as_view(), name='trainee_update'),
    path('<int:pk>/delete/', views.TraineeDeleteView.as_view(), name='trainee_delete'),
]
