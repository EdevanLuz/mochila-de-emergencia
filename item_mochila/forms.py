from django import forms
from .models import ItemMochila


class ItemMochilaForm(forms.ModelForm):
    class Meta:
        model = ItemMochila
        fields = ['nome', 'quantidade', 'data_validade']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'w-full'}),
            'quantidade': forms.NumberInput(attrs={'class': 'w-full', 'min': '1'}),
            'data_validade': forms.TextInput(attrs={'data-mask': 'date', 'placeholder': 'DD/MM/AAAA'}),
        }
