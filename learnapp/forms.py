from django import forms
from django.contrib.auth.models import User
from learnapp.models import UserProfile
from django_recaptcha.fields import ReCaptchaField


class userForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        # fields = '__all__'
        fields = ['username','email','password']

class userProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['address','street','city','zipcode','user_img']
    captcha = ReCaptchaField()

class updateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username','email']


