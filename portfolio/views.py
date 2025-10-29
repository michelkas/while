from django.shortcuts import render, get_object_or_404
from .models import Portfolio, PortfolioCategory

def show_portfolio(request,pk):
    ports = get_object_or_404( Portfolio.objects.prefetch_related('photo', 'feature', 'detail').only("id", "title", "category", "language", "description", "image", "rate"),pk=pk)
    context = {
        'ports':ports,
        'next_':Portfolio.objects.filter(id__gt = ports.id).order_by('id').first(),
        'previous_': Portfolio.objects.filter(id__lt = ports.id).order_by('-id').first(),
    }

    return render(request, 'portfolio/portfolio_details.html', context)
    