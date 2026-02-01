from django import forms
from .models import Post
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, UsernameField
from django.contrib.auth.models import User
from django.utils.translation import gettext,gettext_lazy as _


class SignUpForm(UserCreationForm):
    password1 = forms.CharField(label='Password',widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter your password'}))
    password2 = forms.CharField(label='Confirm Password(again)',widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Confirm password'}))
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email']
        widgets = {
            'username':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter username'}),
            'first_name':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter first name'}),
            'last_name':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter last name'}),
            'email':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your email'}),
        }
        help_texts = {
        'username': '',
    }

class LoginForm(AuthenticationForm):
    username = UsernameField(widget=forms.TextInput(attrs={'autofocus':True,'class':'form-control','placeholder':'Enter username'}))
    password = forms.CharField(label=_("Password"),strip=False,widget=forms.PasswordInput(attrs={'autocomplate':'current-password','class':'form-control','placeholder':'Enter your password'}))


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','description']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'description':forms.Textarea(attrs={'class':'form-control','rows':4}),
        }