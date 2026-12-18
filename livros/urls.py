



from django.urls import path, include
from .views import Listar_event

app_name = 'livros'

urlpatterns = [
    path('',Listar_event.as_view(), name='listar_livros'),
]
