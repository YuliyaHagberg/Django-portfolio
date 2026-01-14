from django import forms
from django.core.validators import MinLengthValidator
from django.core.exceptions import ValidationError

CHOICES = (
    ('1', 'Login problems'),
    ('2', 'Payment'),
    ('3', 'Bug report'),
    ('4', 'Other')
)

class SupportTicketForm(forms.Form):
    full_name = forms.CharField()
    email = forms.EmailField()
    text = forms.CharField(widget=forms.Textarea, validators=[MinLengthValidator(20)])
    category = forms.ChoiceField(choices=CHOICES)

    def clean_full_name(self):
        if len(self.cleaned_data['full_name'].split()) < 2:
            raise ValidationError("Full name must contain at least two words!")
