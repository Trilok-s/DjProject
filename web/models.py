from django.db import models
from django.core import validators
from django import forms

def start_with(value):
    if value[0] == '':
        raise forms.ValidationError("Please Enter your Name")

def validate_mail(value):
    if "@gmail.com" in value:
        return value
    else:
        raise forms.ValidationError("This field accepts mail id of google only")

def mobile_no(value):
    mobile = str(value)
    if len(mobile) != 10:
        raise forms.ValidationError("Mobile Number Should 10 digit")

def password(value):
    if value[0] == "":
        raise forms.ValidationError("Please Enter your Password!")


class Employee(models.Model):
    eid = models.CharField(max_length=20)
    ename = models.CharField(max_length=100,validators=[start_with])
    eemail= models.EmailField(validators=[validate_mail])
    econtact = models.CharField(max_length=15, validators=[mobile_no])
    password = models.CharField(max_length=20, null=True)
    class Meta:
        db_table = "employee"