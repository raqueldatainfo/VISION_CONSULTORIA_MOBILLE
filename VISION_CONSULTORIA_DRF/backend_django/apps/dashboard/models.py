from django.db import models


class Indicador(models.Model):
    nome = models.CharField(max_length=120)
    valor = models.DecimalField(max_digits=12, decimal_places=2)
    meta = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    descricao = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.nome


class HeatmapPoint(models.Model):
    label = models.CharField(max_length=120)
    x = models.FloatField()
    y = models.FloatField()
    intensidade = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.label
