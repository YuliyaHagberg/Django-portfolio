from django.conf.urls import url
from AppTwo import views

app_name = 'apptwo'

urlpatterns = [
    url(r'^$', views.index, name='index'),
]