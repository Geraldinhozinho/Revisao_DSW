from django.shortcuts import render
from django.views.generic import ListView, DetailView, RedirectView, CreateView, UpdateView 
from .models import Livro, Autor
from .forms import Criar_Autor_Form, Criar_Livro_Form
from django.urls import reverse_lazy


# Create your views here.



class Redirecionamento(RedirectView):
    pattern_name = 'livros:listar_livros'
    
class Listar_livros(ListView):
    model = Livro
    template_name = 'livros/listar_livros.html'
    context_object_name = 'livros'
    
    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)

        contexto['autores'] = Autor.objects.all()

        return contexto
    
class Criar_livros(CreateView):
    model = Livro
    form_class = Criar_Livro_Form
    template_name = 'livros/criar_livros.html'
    success_url = reverse_lazy('livros:listar_livros')
    
class Editar_livros(UpdateView):
    model = Livro
    form_class = Criar_Livro_Form
    template_name = "livros/criar_livros.html"
    
    def get_success_url(self):
        autor_id = self.kwargs.get('autor_id')

        if autor_id:
            return reverse_lazy('livros:detalhes_autor', kwargs={'pk': autor_id})

        return reverse_lazy('livros:listar_livros')
    
    
class Detalhes_autor(DetailView):
    model = Autor
    template_name = 'livros/detalhes_autor.html'
    context_object_name = 'detalhes'
    
class Criar_autor(CreateView):
    model = Autor
    form_class = Criar_Autor_Form
    template_name = 'livros/criar_autor.html'
    success_url = reverse_lazy('livros:listar_livros')

class Editar_autor(UpdateView):
    model = Autor
    form_class = Criar_Autor_Form
    template_name = "livros/criar_autor.html"
    success_url = reverse_lazy("livros:listar_livros")
    
    