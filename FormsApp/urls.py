from django.conf.urls import url
from django.contrib import admin
from FormsApp import views

app_name = 'formsapp'

urlpatterns = [
    url(r'^form/', views.form, name='form'),
    url(r'^$', views.index, name='index'),
    url(r'^admin/', admin.site.urls),
]