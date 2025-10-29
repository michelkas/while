from django.shortcuts import render, get_object_or_404
from staff.models import Staff, Link
from django.utils import timezone
from portfolio.models import Portfolio, PortfolioCategory
from general.models import Welcome, About, Service, Testimonial

def index(request):

    categories = []
    for value, label in PortfolioCategory.choices:
        css = value.replace("_", "-")
        categories.append({ "value": value, "label": label, "css": css,
        })

    qs = Portfolio.objects.only("id", "title", "category", "language", "description", "image", "rate").prefetch_related("language").order_by("-created_at")

    # Préparer les données à passer au template
    portfolios = []
    for p in qs:
        portfolios.append({
            "id": p.id,
            "title": p.title,
            "description": p.description,
            "image_url": p.image.url if p.image else "",
            "category_value": p.category,
            "category_label": p.get_category_display(),
            "category_css": (p.category or "").replace("_", "-"),
            "rate": p.rate,
            "languages": [lang.name for lang in p.language.all()],
        })


    context={
        "welcome": Welcome.objects.only( "id","title", "message", "image").first(),
        "staff_admin": Staff.objects.filter(admin = True).prefetch_related('links').only("id","user","first_name", "name", "last_name", "role", "email"), 
        "staff": Staff.objects.exclude(admin=True).prefetch_related("links").only("id","user", "first_name", "name", "last_name", "role", "email"),
        "about": About.objects.only("id", "title", "description", "image_1", "image_2", "devise").order_by("-id").first(),
        "services": Service.objects.only("id", "title", "description", "icon").order_by("-id"), 
        "testimonial": Testimonial.objects.only("id", "fullname", "role", "image", "testimonial"),
        "portfolios": portfolios,
        "categories": categories,
        "team_count":Staff.objects.count(),
        'year': int(timezone.now().year) - 2024,
    }

    return render(request, 'index.html', context)
