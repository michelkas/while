from django import forms
from .models import Portfolio, Language

class PortfolioForm(forms.ModelForm):
    class Meta:
        model = Portfolio
        fields = ["title","category", "language", "rate","link","description", "image"]
        labels = {
            "title":"titre", 
            "category":"categorie",
            "language": "langage",
        }
        widgets = {
            "title" :forms.TextInput(attrs={
                'class':'form-control'
            }),
            "category": forms.Select(attrs={
                'class':'form-control'
            }),
            "language": forms.CheckboxSelectMultiple(attrs={
                'class':'form-control'
            }), 
            "image": forms.FileInput(attrs={
                'class':'form-control'
            }),
        }

class LanguageForm(forms.ModelForm):
    class Meta:
        model = Language
        fields = ["name"]
        labels = {'name':'langage'}
        widgets={'mane':forms.TextInput(attrs={'class':'form-control'})}

