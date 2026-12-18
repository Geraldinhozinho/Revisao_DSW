from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, RedirectView, UpdateView
from .models import Event
from .forms import EventModelForm

from django.utils import timezone
# Create your views here.


class Redirecionamento(RedirectView):
    pattern_name = 'events:listar_event'
    
class EventListView(ListView):
    model = Event
    template_name = 'event/listar_event.html'
    context_object_name = 'events'
    
    def get_queryset(self):
        hoje = timezone.localdate()

        return Event.objects.filter(date__gte=hoje).order_by('date')

class EventDetailView(DetailView):
    model = Event
    template_name = 'event/event_detail.html'
    context_object_name = 'event'
    
class EventCreateView(CreateView):
    model = Event
    form_class = EventModelForm
    template_name = 'event/event_create.html'
    
    def get_success_url(self):
        return reverse_lazy('events:detail', kwargs={'pk': self.object.pk})

class EventUpdateView(UpdateView):
    model = Event
    form_class = EventModelForm
    template_name = 'event/event_create.html'
    success_url = reverse_lazy('events:index')
    
class EventDeleteView(DeleteView):
    model = Event
    template_name = 'event/event_delete.html'
    success_url = reverse_lazy('events:index')
    
    
    
    
    
    
    