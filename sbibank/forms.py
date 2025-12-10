from django import forms
from .models import createaccount
from .models import login 

class accountpage(forms.ModelForm):
    acc_email = forms.EmailField(required=True) 
    class Meta:
        model=createaccount
        fields=['create_acc_number','acc_holder_name','acc_holder_age','acc_holder_pancard','acc_holder_country','country_postalcode','acc_email']

class loginpage(forms.ModelForm):
    enter_email_id = forms.EmailField(required=True) 
    class Meta:
        model=login
        fields="__all__"

class updateform(forms.ModelForm):
    class Meta:
        model=createaccount
        fields=['acc_holder_name','acc_holder_age','acc_holder_pancard','acc_holder_country','country_postalcode']