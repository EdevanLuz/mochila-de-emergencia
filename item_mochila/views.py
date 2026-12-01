from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView
from django.urls import reverse, reverse_lazy
from django.http import HttpResponse
from .models import ItemMochila
from .forms import ItemMochilaForm


class ItemCreateView(CreateView):
    model = ItemMochila
    form_class = ItemMochilaForm
    template_name = 'item_mochila/item_form.html'

    def form_valid(self, form):
        self.object = form.save()
        response = HttpResponse()
        response['HX-Redirect'] = reverse('item_mochila:item_list')
        return response


class ItemUpdateView(UpdateView):
    model = ItemMochila
    form_class = ItemMochilaForm
    template_name = 'item_mochila/item_form.html'

    def form_valid(self, form):
        self.object = form.save()
        response = HttpResponse()
        response['HX-Redirect'] = reverse('item_mochila:item_list')
        return response


class ItemDeleteView(DeleteView):
    model = ItemMochila
    success_url = reverse_lazy('item_mochila:item_list')


class ItemListView(ListView):
    model = ItemMochila
    template_name = 'item_mochila/item_list.html'
    context_object_name = 'items'
