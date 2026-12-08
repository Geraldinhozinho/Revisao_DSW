from django.contrib import admin
from .models import Livro, Autor, Categoria
# Register your models here.



@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'ano_publicacao', 'disponivel']
    search_fields = ['titulo', 'autor']
    list_filter = ['disponivel', 'categorias']
    filter_horizontal = ['categorias']
    
class LivroInline(admin.TabularInline):
    model = Livro
    extra = 1

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    inlines = [LivroInline]