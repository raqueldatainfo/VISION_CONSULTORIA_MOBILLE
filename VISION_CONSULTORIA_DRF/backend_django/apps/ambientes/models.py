from django.db import models


class Ambiente(models.Model):
    nome = models.CharField(max_length=120)
    descricao = models.TextField(blank=True)
    capacidade_total = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def vagas_livres(self):
        ocupadas = self.vagas.filter(ocupada=True).count()
        return max(self.capacidade_total - ocupadas, 0)

    def lotacao_atual(self):
        return self.vagas.filter(ocupada=True).count()

    def __str__(self) -> str:
        return self.nome


class VagaEstacionamento(models.Model):
    ambiente = models.ForeignKey(Ambiente, on_delete=models.CASCADE, related_name="vagas")
    identificador = models.CharField(max_length=120)
    ocupada = models.BooleanField(default=False)
    reservado = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.ambiente.nome} - {self.identificador}"


class LoteOcupacao(models.Model):
    ambiente = models.ForeignKey(Ambiente, on_delete=models.CASCADE, related_name="lotes")
    nome = models.CharField(max_length=120)
    capacidade = models.PositiveIntegerField(default=0)
    ocupacao_atual = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def disponibilidade(self):
        return max(self.capacidade - self.ocupacao_atual, 0)

    def __str__(self) -> str:
        return f"{self.ambiente.nome} - {self.nome}"
