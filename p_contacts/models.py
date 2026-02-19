from django.db import models
from p_users.models import *


# Create your models here.


class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=3, unique=True)

    def __str__(self):
        return f'{self.name}-{self.code}'

    class Meta:
        ordering = ['name']


class City(models.Model):
    name = models.CharField(max_length=100)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name="cities")

    def __str__(self):
        return f"{self.name}, {self.country.name}"

    class Meta:
        ordering = ['name']


class Contact(models.Model):
    avatar = models.ImageField(upload_to='img', null=True, blank=True)
    name = models.CharField(max_length=30)
    email = models.EmailField(max_length=100, null=True, blank=True)
    creat_date = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.avatar:
            self.avatar = 'img/d_avatar.jpg'
        super().save(*args, **kwargs)


class PhoneNumber(models.Model):
    phone = models.CharField(max_length=15)
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name="phone", null=True, blank=True)

    def __str__(self):
        return f'{self.phone}'


class CountryContacts(models.Model):
    country = models.CharField(max_length=100, null=True, blank=True)
    code = models.CharField(max_length=3, null=True, blank=True)
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name="country", null=True, blank=True)

    def __str__(self):
        return f'{self.country}-{self.code}'


class CityContacts(models.Model):
    city = models.CharField(max_length=100, null=True, blank=True)
    country = models.ForeignKey(CountryContacts, on_delete=models.CASCADE, related_name="cities_contact", null=True,
                                blank=True)
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name="city", null=True, blank=True)

    def __str__(self):
        return self.city


class Address(models.Model):
    address = models.CharField(max_length=300, null=True, blank=True)
    city = models.ForeignKey(CityContacts, on_delete=models.CASCADE, related_name='addresses', null=True, blank=True)
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name="address", null=True, blank=True)

    def __str__(self):
        return f'{self.address}-{self.city}'
