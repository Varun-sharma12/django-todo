from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomCreationForm(UserCreationForm):
  username = forms.CharField(
        label="Username",
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        
    )
  password1 = forms.CharField(
    label="password",
    widget=forms.PasswordInput(attrs={'class':'form-control'}),
    help_text="Enter you Password"
  )
  password2 = forms.CharField(
    label="Confirm Password",
    widget=forms.PasswordInput(attrs={'class':'form-control'}),
    help_text="Re-enter Your Password",

  )

class Meta:
  model=User
  fields = ("username",)
  widgets = {
    'username' : forms.TextInput(attrs={'class':'form-control'}),

  }

  labels = {
    'username': 'UserName',
  }

def clean_username(self):
  username = self.cleaned_data['username']
  if User.objects.filter(username=username).exists():
    raise forms.ValidationError("This Username is already taken")
  return username