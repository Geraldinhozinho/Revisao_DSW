from django.contrib import admin
from .models import Livro, Autor, Categoria
# Register your models here.



@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'mostrar_autores', 'ano_publicacao', 'disponivel']
    search_fields = ['titulo', 'autor__nome']
    list_filter = ['disponivel', 'categorias']
    filter_horizontal = ['categorias']
    
    @admin.display(description='Autores')
    def mostrar_autores(self, obj):
        autores = obj.autor.all()
        nomes = []
        for autor in autores:
            nomes.append(autor.nome)
        return ', '.join(nomes)