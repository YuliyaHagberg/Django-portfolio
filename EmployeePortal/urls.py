from django.urls import path
from . import views

# Template tagging
app_name = 'employeeportal'

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('preview/', views.preview, name='preview'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='logout'),
    path('special/', views.special, name='special'),
]
