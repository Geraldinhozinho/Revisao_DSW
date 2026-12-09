





from django import forms
from .models import Autor


class Criar_Autor_Form(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome', 'nacionalidade']
        labels = {'nome': 'Nome do autor: *','nacionalidade': "Nacionalidade: "  }