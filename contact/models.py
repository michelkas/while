from django.db import models
from tinymce.models import HTMLField
from phonenumber_field.modelfields import PhoneNumberField

class Contact(models.Models):
    email = models.EmailField()
    tel = PhoneNumberField("Téléphone", region='CD' ,null= True, blank= True, unique= True)
    adress = HTMLField(null=True, blank=True)
    open_hours = HTMLField(null=True, blank=True)
    open_days = HTMLField(null=True, blank=True)

