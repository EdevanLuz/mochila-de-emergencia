from django import forms
from .models import ItemMochila


class ItemMochilaForm(forms.ModelForm):
    class Meta:
        model = ItemMochila
        fields = ['nome', 'data_validade']
