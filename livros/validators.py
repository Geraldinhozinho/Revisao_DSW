

from django.utils import timezone
from django.core.exceptions import ValidationError


def ano_publicacao(ano):
    ano_atual = timezone.now().year
    if ano < 1450 or ano > ano_atual:
        raise ValidationError({
            'ano_publicacao':f'O ano de publicação não pode ser menor que 1450 e nem maior que {ano_atual}'
        })
        
def paginas(paginas):
    if paginas < 0 or paginas > 5000:
        raise ValidationError({
            'paginas':'O número de páginas deve ser maior que 0 e menor que 5000'
        })
        
def isbn(valor):
    if len(valor) != 13:
        raise ValidationError({
            'isbn':'O número de dígitos deve ser igual a 13'
        })
