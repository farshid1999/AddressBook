from django import forms
from .models import *
from django.core.validators import RegexValidator, EmailValidator

class ContactModelForm(forms.ModelForm):
    avatar = forms.ImageField(required=False, widget=forms.FileInput(attrs={'class': 'form-control'}))
    class Meta:
        model = Contact
        fields = ['name','email','avatar']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

class PhonenumberModelForm(forms.ModelForm):
   class Meta:
       model = PhoneNumber
       fields = ['phone']
       widgets = {
           'phone':forms.TextInput(attrs={'class':'form-control'})
       }

class CountrycontactModelForm(forms.ModelForm):
   class Meta:
       model = CountryContacts
       fields = ['country','code']
       widgets = {
           'country':forms.TextInput(attrs={'class':'form-control'}),
           'code': forms.TextInput(attrs={'class': 'form-control'}),
       }

class CitycontactModelForm(forms.ModelForm):
   class Meta:
       model = CityContacts
       fields = ['city']
       widgets = {
           'city':forms.TextInput(attrs={'class':'form-control'})
       }

class AddressModelForm(forms.ModelForm):
   class Meta:
       model = Address
       fields = ['address']
       widgets = {
           'address':forms.TextInput(attrs={'class':'form-control'})
       }

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s]+$',
                message="The name can only contain letters and spaces."
            )
        ]
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control'}),
        validators=[EmailValidator(message="Ensert a Valid Email.")]
    )

    phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        validators=[
            RegexValidator(
                regex=r'^\+?[\d\s-]+$',
                message="Enter a Valid Phone Number. (Example: +989123456789)"
            )
        ]
    )

    country = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s]+$',
                message="نام کشور فقط می‌تواند شامل حروف و فاصله باشد."
            )
        ]
    )
    code=forms.CharField(
        max_length=3,
        widget=forms.TextInput(attrs={'class':'form-control'}),
    )

    city = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z\s]+$',
                message="نام شهر فقط می‌تواند شامل حروف و فاصله باشد."
            )
        ]
    )

    address = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        required=False
    )


    avatar = forms.ImageField(
        required=False,
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )
