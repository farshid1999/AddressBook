from django.contrib import admin
from .models import *
from .forms import *
# Register your models here.

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    pass

@admin.register(PhoneNumber)
class PhoneNumberAdmin(admin.ModelAdmin):
    pass

@admin.register(CountryContacts)
class CountryAdmin(admin.ModelAdmin):
    ordering = ['country']

@admin.register(CityContacts)
class CityAdmin(admin.ModelAdmin):
    ordering = ['city']

@admin.register(Address)
class PhoneNumberAdmin(admin.ModelAdmin):
    pass




# @admin.register(Country)
# class PhoneNumberAdmin(admin.ModelAdmin):
#     ordering = ['name']
#
# @admin.register(City)
# class PhoneNumberAdmin(admin.ModelAdmin):
#     ordering = ['name']
