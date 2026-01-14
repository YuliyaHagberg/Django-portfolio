from django.shortcuts import render
#from django.http import HttpResponse
from .models import Webpage, Topic, AccessRecord

# Create your views here.
def index(request):
    webpages_list = AccessRecord.objects.order_by('date')
    my_dict = {'insert_me':"Hello, I am from views.py",
               'welcome': "Welcome to my page!",
               'course_name': "Python + AI",
               'students_today': 30,
               'my_name': "Yuliya Hagberg",
               'webpages': Webpage.objects.all(),
               'records': AccessRecord.objects.all(),
               'access_records': webpages_list
               }
    return render(request, 'AppTwo/index.html', context=my_dict)
