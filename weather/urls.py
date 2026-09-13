from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_city, name='add_city'),
    path('city/<int:city_id>/', views.city_detail, name='city_detail'),
    path('city/<int:city_id>/refresh/', views.refresh_city, name='refresh_city'),
    path('register/', views.register, name='register'),
]