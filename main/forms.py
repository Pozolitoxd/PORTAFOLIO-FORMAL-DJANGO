from django import forms
from .models import Proyecto

class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = ['titulo', 'descripcion', 'imagen', 'url_proyecto', 'url_github', 'tecnologias']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del proyecto'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descripción del proyecto'}),
            'url_proyecto': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'URL del proyecto (opcional)'}),
            'url_github': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'URL de GitHub (opcional)'}),
            'tecnologias': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tecnologías utilizadas (opcional)'}),
        } 