from django.shortcuts import render
from django.views.generic import ListView, DetailView, RedirectView, CreateView, UpdateView 
from .models import Event

from django.urls import reverse_lazy


# Create your views here.



class Redirecionamento(RedirectView):
    pattern_name = 'events:listar_event'
    
class Listar_event(ListView):
    model = Event
    template_name = 'event/listar_event.html'
    context_object_name = 'events'
    
    
    
    