from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('portfolio/<pk>', views.show_portfolio,name='show_portfolio' ),
]