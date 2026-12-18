from django.db import models
from .validators import validate_future_date
from django.core.validators import MinLengthValidator,MinValueValidator, MaxValueValidator, FileExtensionValidator


# Create your models here.

class Event(models.Model):
    title = models.CharField(verbose_name="Títule", max_length=100, validators=[MinLengthValidator(5)])
    date = models.DateField(verbose_name="Data", validators=[validate_future_date])
    capacity = models.PositiveIntegerField(verbose_name="Capacidade", validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField(verbose_name="Online", default=False)
    link = models.URLField(verbose_name="Link", blank=True)
    banner = models.FileField(verbose_name="Banner", upload_to="media/", blank=True, null=True, validators=[FileExtensionValidator(["jpg", "jpeg", "png"])])


