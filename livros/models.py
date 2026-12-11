from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.core.validators import MinLengthValidator
from .validators import ano_publicacao, paginas, isbn
# Create your models here.




class Livro(models.Model):
    titulo = models.CharField(validators=[MinLengthValidator(3)] ,max_length=200)
    ano_publicacao = models.IntegerField(validators=[ano_publicacao])
    disponivel = models.BooleanField(default=True)
    paginas = models.PositiveIntegerField( validators=[paginas], null=True, blank = True)
    isbn = models.CharField(validators=[isbn], max_length=13, null=True, blank = True)

    autor = models.ManyToManyField('Autor', related_name= 'livros')
    categorias = models.ManyToManyField('Categoria', related_name='livros_categoria', blank=True)
     
    class Meta:
        ordering = ['titulo']
        verbose_name = 'Livros'
        verbose_name_plural = 'Livros'
        
    def clean(self):
        super().clean()
        
        self.titulo = ' '.join(self.titulo.split())
        
        if len(self.titulo)<3:
            raise ValidationError({
                'titulo': 'O título precisa ter pelo menos 3 caracteres.'
            })
        
        ano_atual = timezone.now().year

        if self.ano_publicacao > ano_atual:
            raise ValidationError({
                'ano_publicacao': 'O ano não pode ser posterior ao ano atual.'
            })

        if not self.disponivel and not self.isbn:
            raise ValidationError({
                'isbn': 'O ISBN é obrigatório quando o livro está indisponível.'
            })


    def __str__ (self):
        return self.titulo
    
class Autor(models.Model):
    nome = models.CharField(max_length=120)
    nacionalidade = models.CharField(max_length=50, blank=True, null=True)
    
    class Meta:
        ordering = ['nome']
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'
    
    def __str__ (self):
        return self.nome
    
class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    
    class meta:
        ordering = ['nome']
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
                
    def __str__ (self):
        return self.nome