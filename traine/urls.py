from django.urls import path

from . import views

app_name = 'traine'

urlpatterns = [
    path('', views.trainee_list, name='trainee_list'),
    path('add/', views.trainee_add, name='trainee_add'),
    path('<int:pk>/', views.trainee_detail, name='trainee_detail'),
    path('<int:pk>/edit/', views.trainee_update, name='trainee_update'),
    path('<int:pk>/delete/', views.trainee_delete, name='trainee_delete'),
]
