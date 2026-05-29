from django.db import models


class AuditLog(models.Model):
    user = models.CharField(max_length=150)
    acao = models.CharField(max_length=120)
    tabela = models.CharField(max_length=120)
    registro_id = models.CharField(max_length=120)
    diff = models.JSONField(default=dict, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-timestamp"]

    def __str__(self) -> str:
        return f"{self.user} - {self.acao} - {self.tabela}"
