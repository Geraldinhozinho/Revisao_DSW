from django.db import models
# Create your models here.




class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    ano_publicacao = models.IntegerField()
    disponivel = models.BooleanField(default=True)
    
    autor = models.ForeignKey('Autor', on_delete=models.PROTECT, related_name= 'livros')
    categorias = models.ManyToManyField('Categoria', related_name='livros_categoria', blank=True)
     
    class Meta:
        ordering = ['titulo']
        verbose_name = 'Livros'
        verbose_name_plural = 'Livros'
        
        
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