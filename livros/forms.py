





from django import forms
from .models import Autor, Livro


class Criar_Autor_Form(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome', 'nacionalidade']
        labels = {'nome': 'Nome do autor*','nacionalidade': "Nacionalidade "  }
        
        
        
class Criar_Livro_Form(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['titulo', 'ano_publicacao', 'disponivel', 'paginas', 'isbn', 'autor', 'categorias' ]
        labels = {'titulo': 'Titulo', 'ano_publicacao': 'Ano de publicação', 'autor':'Autor', 'categorias': 'Categorias', 'disponivel':'Disponibilidade', 'isbn':'ISBN','paginas':'Páginas'}
        widgets = {
            'titulo': forms.TextInput(attrs={"class":"inputs"}),
            'ano_publicacao': forms.NumberInput(attrs={"class":"inputs"}),
            'disponivel': forms.CheckboxInput(attrs={"class":"inputs"}),
            'paginas': forms.NumberInput(attrs={"class":"inputs"}),
            'isbn': forms.TextInput(attrs={"class":"inputs"}),
            'autor': forms.CheckboxSelectMultiple(attrs={"class":"inputs"}),
            'categorias': forms.CheckboxSelectMultiple(attrs={"class":"inputs"}),
        }
         