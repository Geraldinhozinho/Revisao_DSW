



from django.urls import path, include
from .views import Listar_livros, Detalhes_autor, Criar_autor, Criar_livros

app_name = 'livros'

urlpatterns = [
    path('',Listar_livros.as_view(), name='listar_livros'),
    path('destalhes/<int:pk>',Detalhes_autor.as_view(), name='detalhes_autor'),
    path('criar_autor/', Criar_autor.as_view(), name='criar_autor'),
    path('criar_livros/', Criar_livros.as_view(), name='criar_livro')
]
