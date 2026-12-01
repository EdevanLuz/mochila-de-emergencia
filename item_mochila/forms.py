from django import forms
from .models import ItemMochila


class ItemMochilaForm(forms.ModelForm):
    class Meta:
        model = ItemMochila
        fields = ['nome', 'quantidade', 'data_validade']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'w-full'}),
            'quantidade': forms.NumberInput(attrs={'class': 'w-full', 'min': '1'}),
            'data_validade': forms.DateInput(
                attrs={'type': 'text', 'data-mask': 'date', 'placeholder': 'DD/MM/AAAA'},
                format='%d/%m/%Y'
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['data_validade'].input_formats = ('%d/%m/%Y',)
