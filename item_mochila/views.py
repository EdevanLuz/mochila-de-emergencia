from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView
from django.urls import reverse, reverse_lazy
from django.http import HttpResponse
from django.utils import timezone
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

    def get_queryset(self):
        qs = super().get_queryset()
        status = self.request.GET.get('status')
        today = timezone.now().date()
        
        if status == 'valid':
            qs = qs.filter(data_validade__isnull=False).filter(data_validade__gte=today)
        elif status == 'expired':
            qs = qs.filter(data_validade__isnull=False).filter(data_validade__lt=today)
        
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        all_items = ItemMochila.objects.all()
        total = all_items.count()
        valid_count = 0
        expired_count = 0
        today = timezone.now().date()
        
        for item in all_items:
            if item.data_validade:
                delta = (item.data_validade - today).days
                if delta < 0:
                    expired_count += 1
                else:
                    valid_count += 1
            else:
                valid_count += 1

        context['total_items'] = total
        context['valid_items'] = valid_count
        context['expired_items'] = expired_count
        return context
