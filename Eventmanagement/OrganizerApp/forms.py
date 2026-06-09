from django.contrib.auth.forms import UserCreationForm
from django import forms
from OrganizerApp.models import User
from OrganizerApp.models import Booking

class UserRegisterForm(UserCreationForm): 
    password1=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter password'}))
    password2=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Confirm your password'}))  
    class Meta:
        model=User
        fields=['username','email','password1','password2']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your username'}),
            'email':forms.EmailInput(attrs={'class':'form-control','placeholder':'Enter your email'}),
        }



class BookingCreateForm(forms.ModelForm):
    class Meta:
        model=Booking
        fields=['customer_name','customer_phone','address','booking_date']
        widgets={
            
            'customer_name':forms.TextInput(attrs={'class':'form-control'}),
            'customer_phone':forms.TextInput(attrs={'class':'form-control', 'maxlength': '10'}),
            'address':forms.Textarea(attrs={'class':'form-control'}),
            'booking_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'})
        }