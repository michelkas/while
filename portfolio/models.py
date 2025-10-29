from django.db import models
from tinymce.models import HTMLField
from django.utils.html import format_html

class PortfolioCategory(models.TextChoices):
    # 🔧 Développement & Technologie
    WEB_DEVELOPMENT = "web_development", "Développement Web"
    MOBILE_APP = "mobile_app", "Application Mobile"
    SOFTWARE = "software", "Logiciel & Système"
    AI_PROJECT = "ai_project", "Intelligence Artificielle"
    #DATA_SCIENCE = "data_science", "Science des Données"

    # 🎨 Design & Création
    UI_UX = "ui_ux", "Design UI/UX"
    #GRAPHIC_DESIGN = "graphic_design", "Design Graphique"
    #BRANDING = "branding", "Branding & Identité Visuelle"
    #VIDEO_EDITING = "video_editing", "Montage Vidéo"
    #PHOTOGRAPHY = "photography", "Photographie"

    # 💡 Communication & Marketing
    #DIGITAL_MARKETING = "digital_marketing", "Marketing Digital"
    SOCIAL_MEDIA = "social_media", "Gestion Réseaux Sociaux"
    #CONTENT_CREATION = "content_creation", "Création de Contenu"
    #ADVERTISING = "advertising", "Publicité & Campagnes"

    # 🏛️ Événements & Expositions
    #EXHIBITION = "exhibition", "Exposition / Salon"
    #MUSEUM = "museum", "Musée & Culture"
    #CONFERENCE = "conference", "Conférence / Atelier"


class Language(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "language"
       

    def __str__(self):
        return self.name


class Portfolio(models.Model):
    title = models.CharField("Titre",  max_length=255, null=False)
    category = models.CharField("categorie", max_length=255,choices=PortfolioCategory.choices, default=PortfolioCategory.WEB_DEVELOPMENT, null=True)
    language = models.ManyToManyField(Language, related_name='language')
    description = HTMLField(blank=True)
    image = models.FileField(upload_to='portfolio/' ,default='portfolio/default.webp')
    rate = models.IntegerField(null=True)
    link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True , null=True)
     
    class Meta:
       db_table = "portfolio"
       verbose_name = "portfolio"


    def image_preview(self):
        if self.image:
            return format_html('<img src="{}" width="30" height="30" style="object-fit: cover; border-radius: 50%;" />', self.image.url)
        return "(Pas d'image)"
    image_preview.short_description = "Aperçu"
     
    def __str__(self):
        return self.title  

    def formatted_created_at(self):
        if self.created_at:
            return self.created_at.strftime("%d/%m/%Y %H:%M")
        return ""
    
class Photo(models.Model):
    post = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name='photo')
    photos = models.ImageField(upload_to='photos/')
    created_at = models.DateTimeField(auto_now_add=True , null=True)

    def photos_preview(self):
        if self.photos:
            return format_html('<img src="{}" width="30" height="30" style="object-fit: cover; border-radius: 50%;" />', self.photos.url)
        return "(Pas d'image)"
    photos_preview.short_description = "Aperçu"

class Feature(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name = 'feature')
    key_feature = models.CharField(max_length = 255, blank = True)

class Detail_portfolio(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name='detail')
    overview = HTMLField(blank=True)
    challenge = HTMLField(blank=True)
    solution = HTMLField(blank=True)
