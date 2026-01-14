from django.conf.urls import url
from Bookstore import views

# Template tagging
app_name = 'bookstore'

urlpatterns = [
    url(r'^books/', views.books, name='books'),
    url(r'^about/', views.about, name='about'),
    url(r'^$', views.index, name='index'),
    url(r'^relative/$', views.relative, name='relative'),
]
