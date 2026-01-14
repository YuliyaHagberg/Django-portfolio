from django import forms
from django.contrib.auth.models import User
from EmployeePortal.models import UserProfileInfo

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta():
        model = User
        fields = ('username', 'email', 'password')

class UserProfileInfoForm(forms.ModelForm):
    class Meta():
        model = UserProfileInfo
        fields = ('portfolio_link', 'linkedin', 'profile_pic')
