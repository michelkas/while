from django.shortcuts import render, get_object_or_404
from .models import Portfolio, PortfolioCategory

def show_portofolio(request,id_portfolio):
    context = {
        'ports':get_object_or_404( Portfolio.objects.prefetch_related('photo').only("id", "title", "category", "language", "description", "image", "rate"),pk= id_portfolio)
    }

    return render(request, 'portfolio/portfolio_details.html', context)
    