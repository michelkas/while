from django.contrib import admin
from django.utils.html import format_html
from .models import Service, About, Detail_service, Include_service, Processus_service, Welcome, Testimonial

class Detail_serviceAdmin(admin.StackedInline):
    model = Detail_service
    extra = 1

class Include_serviceAdmin(admin.StackedInline):
    model = Include_service
    extra = 1

class Processus_serviceAdmin(admin.StackedInline):
    model = Processus_service
    extra = 1

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    model = Service
    list_display = ["title", "supervisor__name", "image_preview"]
    inlines = [Detail_serviceAdmin, Include_serviceAdmin, Processus_serviceAdmin]


    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="30" height="30" style="object-fit: cover; border-radius: 50%;" />', obj.image.url)
    image_preview.short_description = 'image'

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    model = About
    list_display = ["title", "devise","image_1_preview", "image_2_preview"]

    def image_1_preview(self, obj):
        if obj.image_1:
            return format_html('<img src="{}" width="30" height="30" style="object-fit: cover; border-radius: 50%;" />', obj.image_1.url)
    image_1_preview.short_description = 'image_1'

    def image_2_preview(self, obj):
        if obj.image_1:
            return format_html('<img src="{}" width="30" height="30" style="object-fit: cover; border-radius: 50%;" />', obj.image_2.url)
    image_2_preview.short_description = 'image_2'



@admin.register(Welcome)
class WelcomeAdmin(admin.ModelAdmin):
    model = Welcome
    list_display = ["title"]

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    model = Testimonial
    list_display = ["fullname", "role"]