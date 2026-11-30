from django.views.generic.edit import CreateView
from django.views.generic import ListView
from django.urls import reverse_lazy
from .models import ItemMochila
from .forms import ItemMochilaForm


class ItemCreateView(CreateView):
    model = ItemMochila
    form_class = ItemMochilaForm
    template_name = 'item_mochila/item_form.html'
    success_url = reverse_lazy('item_mochila:item_create')


class ItemListView(ListView):
    model = ItemMochila
    template_name = 'item_mochila/item_list.html'
    context_object_name = 'items'
