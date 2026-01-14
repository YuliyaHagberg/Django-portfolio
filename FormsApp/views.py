from django.shortcuts import render
from django.http import HttpResponse
from FormsApp import forms

# Create your views here.
def index(request):
    return render(request, 'FormsApp/index.html')

def form(request):
    form = forms.SupportTicketForm()

    if request.method == 'POST':
        form = forms.SupportTicketForm(request.POST)

        if form.is_valid():
            print("Validation success!")
            print('Full name:' + form.cleaned_data['full_name'])
            print('E-mail:' + form.cleaned_data['email'])
            print('Text:' + form.cleaned_data['text'])
            print('Category:' + form.cleaned_data['category'])

    return render(request, 'FormsApp/form.html', {'form': form})
