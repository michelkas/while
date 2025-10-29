
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Staff  

@receiver(post_save, sender=Staff)    
def create_user(sender, instance, created, **kwargs):
   if created:
        if not instance.user:
            username = f"{instance.name.lower()}{instance.first_name.lower()}"
            password = f"{instance.name.lower()}2025"
            user = User.objects.create_user(
                    username=username,
                    password=password,
                    first_name=instance.first_name,
                    last_name=instance.name,
                    email= instance.email,
                    is_staff=False
            )
            instance.user = user
            instance.save()
        
     