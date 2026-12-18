
from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_future_date(value):
    hoje = timezone.localdate()

    if value < hoje:
        raise ValidationError(
            'A data %(value)s não pode ser anterior a hoje.',
            params={'value': value}
        )
        

def validate_file_size(value):
    limite = 2 * 1024 * 1024

    if value.size > limite:
        raise ValidationError(
            'O arquivo não pode ultrapassar 2 MB.'
        )