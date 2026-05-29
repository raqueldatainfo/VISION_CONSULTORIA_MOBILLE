from django.db import models


class Pessoa(models.Model):
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.nome


class TagRFID(models.Model):
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE, related_name="tags")
    uid = models.CharField(max_length=64, unique=True)
    descricao = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.uid


class Biometria(models.Model):
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE, related_name="biometrias")
    tipo = models.CharField(max_length=80)
    valor_hash = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.pessoa.nome} - {self.tipo}"


class RegistroAcesso(models.Model):
    STATUS_CHOICES = [
        ("GRANTED", "Concedido"),
        ("DENIED", "Negado"),
    ]
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE, related_name="registros")
    tag = models.ForeignKey(TagRFID, on_delete=models.SET_NULL, null=True, blank=True, related_name="registros")
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default="GRANTED")
    fonte = models.CharField(max_length=120, default="RFID")
    criado_por = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.pessoa.nome} - {self.timestamp.isoformat()}"
