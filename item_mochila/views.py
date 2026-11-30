from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .models import ItemMochila
from .forms import ItemMochilaForm


class ItemCreateView(CreateView):
    model = ItemMochila
    form_class = ItemMochilaForm
    template_name = 'item_mochila/item_form.html'
    # Redireciona para a mesma página após o sucesso, evitando 404 na raiz
    success_url = reverse_lazy('item_create')
