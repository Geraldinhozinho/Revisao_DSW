from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.core.validators import MinLengthValidator
# Create your models here.

class Event(models.Model):
    title = models.CharField(verbose_name="Títule", max_length=100)
    date = models.DateField(verbose_name="Data")
    capacity = models.PositiveIntegerField(verbose_name="Capacidade")
    is_online = models.BooleanField(verbose_name="Online", default=False)
    link = models.URLField(verbose_name="Link", blank=True)


