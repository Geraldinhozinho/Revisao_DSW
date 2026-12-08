
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Mini_biblioteca.settings')
django.setup()

from livros.models import Livro, Autor, Categoria


# ==================================
# CADASTRANDO CATEGORIAS
# ==================================

categorias_dados = [
    'Romance',
    'Ficção Científica',
    'Fantasia',
    'Suspense',
    'Drama',
    'Terror',
    'Aventura',
    'História',
]

categorias = {}

for nome in categorias_dados:
    categoria, criado = Categoria.objects.get_or_create(
        nome=nome
    )

    categorias[nome] = categoria


# ==================================
# CADASTRANDO AUTORES
# ==================================

autores_dados = [
    {
        'nome': 'Machado de Assis',
        'nacionalidade': 'Brasileira'
    },
    {
        'nome': 'Clarice Lispector',
        'nacionalidade': 'Brasileira'
    },
    {
        'nome': 'J. R. R. Tolkien',
        'nacionalidade': 'Britânica'
    },
    {
        'nome': 'George Orwell',
        'nacionalidade': 'Britânica'
    },
    {
        'nome': 'Agatha Christie',
        'nacionalidade': 'Britânica'
    },
]

autores = {}

for dados in autores_dados:
    autor, criado = Autor.objects.get_or_create(
        nome=dados['nome'],
        defaults={
            'nacionalidade': dados['nacionalidade']
        }
    )

    autores[dados['nome']] = autor


# ==================================
# CADASTRANDO LIVROS
# ==================================

livros_dados = [
    {
        'titulo': 'Dom Casmurro',
        'ano': 1899,
        'autor': 'Machado de Assis',
        'disponivel': True,
        'categorias': ['Romance', 'Drama']
    },
    {
        'titulo': 'Memórias Póstumas de Brás Cubas',
        'ano': 1881,
        'autor': 'Machado de Assis',
        'disponivel': True,
        'categorias': ['Romance', 'Drama']
    },
    {
        'titulo': 'A Hora da Estrela',
        'ano': 1977,
        'autor': 'Clarice Lispector',
        'disponivel': True,
        'categorias': ['Romance', 'Drama']
    },
    {
        'titulo': 'O Senhor dos Anéis',
        'ano': 1954,
        'autor': 'J. R. R. Tolkien',
        'disponivel': True,
        'categorias': ['Fantasia', 'Aventura']
    },
    {
        'titulo': '1984',
        'ano': 1949,
        'autor': 'George Orwell',
        'disponivel': False,
        'categorias': ['Ficção Científica', 'Drama']
    },
    {
        'titulo': 'A Revolução dos Bichos',
        'ano': 1945,
        'autor': 'George Orwell',
        'disponivel': True,
        'categorias': ['Drama']
    },
    {
        'titulo': 'Assassinato no Expresso do Oriente',
        'ano': 1934,
        'autor': 'Agatha Christie',
        'disponivel': True,
        'categorias': ['Suspense']
    },
]


for dados in livros_dados:
    livro, criado = Livro.objects.get_or_create(
        titulo=dados['titulo'],
        defaults={
            'ano_publicacao': dados['ano'],
            'disponivel': dados['disponivel']
        }
    )

    livro.autor.set([
        autores[dados['autor']]
    ])

    livro.categorias.set([
        categorias[nome]
        for nome in dados['categorias']
    ])


print('Banco de dados populado com sucesso!')
