from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from manage_cash_app.models import *

class ResisterForm(UserCreationForm):
    class Meta:
        model = AuthUserModel
        fields = ['username', 'email', 'password1', 'password2']

class LoginForm(AuthenticationForm):
    pass

class CashForm(forms.ModelForm):
    class Meta:
        model = CashModel
        fields = '__all__'
        exclude=['user']
        widgets={
            'datetime':forms.DateTimeInput(attrs={
                'type':'datetime-local'
            })
        }

class ExpenseForm(forms.ModelForm):
      class Meta :
        model = ExpenseModel
        fields = '__all__'
        exclude = ['user']
        widgets = {
            'datetime' : forms.DateTimeInput(
                attrs={
                    'type':'datetime-local'
                }
            )
        }