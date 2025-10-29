from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('portfolio/<id_portfolio>', views.show_portofolio,name='show_portfolio' ),
]