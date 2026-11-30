from django import forms
from .models import ItemMochila


class ItemMochilaForm(forms.ModelForm):
    class Meta:
        model = ItemMochila
        fields = ['nome', 'data_validade']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'w-full'}),
            'data_validade': forms.TextInput(attrs={'data-mask': 'date', 'placeholder': 'DD/MM/AAAA'}),
        }
