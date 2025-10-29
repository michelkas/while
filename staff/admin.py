from django.contrib import admin
from .models import Role, Staff, Link
from django.conf import settings

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    model = Role

class LinkInline(admin.TabularInline):
    model = Link
    extra = 1

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    model = Staff
    list_display = ['first_name', 'name', 'last_name', 'role', 'admin']
    list_display_links = ['first_name', 'name', 'last_name']
    inlines = [LinkInline]
    exclude = ['user']

admin.site.site_header = settings.ADMIN_SITE_HEADER 
admin.site.site_title = settings.ADMIN_SITE_TITLE