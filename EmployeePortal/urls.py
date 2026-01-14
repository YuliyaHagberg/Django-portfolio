from django.urls import path
from . import views

# Template tagging
app_name = 'employeeportal'

urlpatterns = [
    path('', views.register, name='register'),
    path('register/', views.register, name='register'),
    path('preview/', views.preview, name='preview'),
]
