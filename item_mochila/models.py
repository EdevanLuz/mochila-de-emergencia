from django.db import models


class ItemMochila(models.Model):
    nome = models.CharField(max_length=100)
    quantidade = models.PositiveIntegerField(default=1, help_text="Quantidade do item")
    data_validade = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.nome
