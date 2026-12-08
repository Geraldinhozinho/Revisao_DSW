from django.shortcuts import render
from django.views.generic import ListView, DetailView, RedirectView
from .models import Livro, Autor
# Create your views here.



class Redirecionamento(RedirectView):
    pattern_name = 'livros:listar_livros'
    
class Listar_livros(ListView):
    model = Livro
    template_name = 'livros/listar_livros.html'
    context_object_name = 'livros'
    
class Detalhes_autor(DetailView):
    model = Autor
    template_name = 'livros/detalhes_autor.html'
    context_object_name = 'detalhes'
    
