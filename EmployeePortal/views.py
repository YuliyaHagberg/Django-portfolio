from django.shortcuts import render
from EmployeePortal.forms import RegisterForm, UserProfileInfoForm
from EmployeePortal.models import UserProfileInfo
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse
from django.contrib.auth import authenticate, login, logout

def register(request):

    registered = False

    if request.method == 'POST':
        register_form = RegisterForm(data=request.POST)
        profile_form = UserProfileInfoForm(data=request.POST)

        if register_form.is_valid() and profile_form.is_valid():
            print("Validation success!")
            user = register_form.save(commit=False)
            user.set_password(user.password)
            user.save()

            profile = profile_form.save(commit=False)
            profile.user = user

            if 'profile_pic' in request.FILES:
                profile.profile_pic = request.FILES['profile_pic']

            profile.save()

            registered = True
        else:
            print(register_form.errors, profile_form.errors)
        
    else:
        register_form = RegisterForm()
        profile_form = UserProfileInfoForm()

    return render(request, 'employeeportal/register.html',
                  {'register_form': register_form,
                  'profile_form': profile_form,
                  'registered': registered
                  }
                  )

@login_required
def index(request):
    profile = UserProfileInfo.objects.get(user=request.user)
    return render(request, 'employeeportal/index.html', {'profile': profile})

def preview(request):
    profiles = UserProfileInfo.objects.all()
    return render(request, 'employeeportal/preview.html', {'profiles': profiles})

@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('employeeportal:index'))

@login_required
def special(request):
    return HttpResponse('You are logged in.')

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user:
            if user.is_active:
                login(request, user)
                return HttpResponseRedirect(reverse('employeeportal:index'))
            else:
                return HttpResponse('Account not active.')
            
        else:
            print('Someone tried to login and failed.')
            print('Username: {} and password {}'.format(username, password))
            return HttpResponse('Invalid login details!')
    else:
        return render(request, 'employeeportal/login.html')
