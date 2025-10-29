from django.contrib import admin
from django.conf import settings
from .models import Portfolio, Language, Photo, Feature, Detail_portfolio
from .forms import PortfolioForm , LanguageForm


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    form = LanguageForm

class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 1

class FeatureInline(admin.TabularInline):
   model = Feature
   extra = 1

class Detail_portfolioInline(admin.StackedInline):
   model = Detail_portfolio
   extra = 1

@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
  form = PortfolioForm
  list_display = ['title', 'category', 'rate', 'image_preview']
  inlines = [PhotoInline, FeatureInline, Detail_portfolioInline]

admin.site.site_header = settings.ADMIN_SITE_HEADER 
admin.site.site_title = settings.ADMIN_SITE_TITLE 