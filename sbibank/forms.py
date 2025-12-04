from django import forms
from .models import createaccount
from .models import login 

class accountpage(forms.ModelForm):
    class Meta:
        model=createaccount
        fields=['create_acc_number','acc_holder_name','acc_holder_age','acc_holder_pancard','acc_holder_country','country_postalcode']

class loginpage(forms.ModelForm):
    class Meta:
        model=login
        fields="__all__"

class updateform(forms.ModelForm):
    class Meta:
        model=createaccount
        fields=['acc_holder_name','acc_holder_age','acc_holder_pancard','acc_holder_country','country_postalcode']