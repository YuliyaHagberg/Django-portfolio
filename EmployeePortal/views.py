from django.shortcuts import render
from EmployeePortal.forms import RegisterForm, UserProfileInfoForm
from EmployeePortal.models import UserProfileInfo

def register(request):

    registered = False

    if request.method == 'POST':
        register_form = RegisterForm(data=request.POST)
        profile_form = UserProfileInfoForm(data=request.POST)

        if register_form.is_valid() and profile_form.is_valid():
            print("Validation success!")
            user = register_form.save()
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

def preview(request):
    profiles = UserProfileInfo.objects.all()

    return render(request, 'employeeportal/preview.html', {'profiles': profiles})
