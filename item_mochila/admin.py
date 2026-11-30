from django.contrib import admin
from .models import ItemMochila


@admin.register(ItemMochila)
class ItemMochilaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'data_validade')
    search_fields = ('nome',)
    list_filter = ('data_validade',)
