



from django.urls import path, include
from .views import Listar_livros, Detalhes_autor, Criar_autor, Editar_autor, Criar_livros, Editar_livros

app_name = 'livros'

urlpatterns = [
    path('',Listar_livros.as_view(), name='listar_livros'),
    path('criar_autor/', Criar_autor.as_view(), name='criar_autor'),
    path('editar_autor/<int:pk>', Editar_autor.as_view(), name='editar_autor'),
    path('destalhes/<int:pk>',Detalhes_autor.as_view(), name='detalhes_autor'),
    path('criar_livros/', Criar_livros.as_view(), name='criar_livro'),
    path('editar_livros/<int:pk>', Editar_livros.as_view(), name="editar_livros"),
    path('editar_livros/<int:pk>/<int:autor_id>', Editar_livros.as_view(), name="editar_livro_autor")
]
