from django.db import models
from django.contrib.auth.models import User

class Role(models.Model):
    name = models.CharField('role',max_length=255, null=False)
    created_at = models.DateTimeField(auto_now_add=True , null=True)

    def __str__(self):
        return f"{self.name}"
    

class Staff(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField('prenom',max_length=255, null=False)
    name = models.CharField('nom',max_length=255, null=False)
    last_name = models.CharField('Post_nom',max_length=255, null=False)
    role = models.ForeignKey(Role, on_delete=models.DO_NOTHING, null=True, blank=True)
    email = models.CharField(max_length=255)
    admin = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.first_name} {self.name}"

class Link(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name="links")
    name  = models.CharField('nom_reseau',max_length=255)
    link = models.URLField('lien')

    def __str__(self):
        return f"{self.name}"