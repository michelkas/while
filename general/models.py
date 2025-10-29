from django.db import models
from tinymce.models import HTMLField
from staff.models import Staff


class Welcome(models.Model):
    title = models.CharField("titre", max_length=255, null=True)
    message = models.TextField()
    image = models.FileField(upload_to='core/', default='core/default.webp')
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.title

class About(models.Model):
    title = models.CharField('titre', max_length=255, null=True)
    description = HTMLField(null=True)
    image_1 = models.ImageField(upload_to="about/", default="about/default.webp")
    image_2 = models.ImageField(upload_to="about/", default="about/default1.webp")
    devise = models.CharField( max_length=255, null=True, blank=True)
    mission = HTMLField(null=True)
    value = HTMLField(null=True)
    vision = HTMLField(null=True)

    
    def __str__(self):
        return self.title    

class Service(models.Model):
    title = models.CharField("titre", max_length=255, null=True)
    description = HTMLField(null=True)
    image = models.ImageField(upload_to="service/", default="service/default.webp")
    icon = models.CharField(max_length=60, blank=True)
    supervisor = models.ForeignKey(Staff, on_delete=models.DO_NOTHING, null=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title    

class Processus_service(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, null=True)
    processus = models.IntegerField(null=True, blank = True)
    name = models.CharField(max_length=255, blank = True)
    description = models.TextField(null=True)

    def __str__(self):
        return self.name    


class Include_service(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=255, blank = True)
    icon = models.CharField(max_length=60, blank=True) 
    description = models.TextField(null=True)
    
    def __str__(self):
        return self.name  

class Detail_service(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, null=True)
    duration = models.CharField("durée",max_length=60, blank=True)
    delivery = models.CharField("Rapport",max_length=60, blank=True)
    team = models.CharField("specialiste(nombre)",max_length=60, blank=True)
    support = models.CharField("heure de travail",max_length=60, blank=True)

    def __str__(self):
        return self.duration   
    
class Testimonial(models.Model):
    fullname = models.CharField("nom complet", max_length=255, null=True)
    role = models.CharField(max_length=90, null=True)
    image = models.ImageField(upload_to="testimonial/", default="testimonial/default.jpg", null=True)
    testimonial = models.TextField(null= True)
    created_at = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        verbose_name = "Temoignage"

    def __str__(self):
        return f"{self.fullname} - {self.role}"