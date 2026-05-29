from django.db import models


class Hardware(models.Model):
    nome = models.CharField(max_length=120)
    modelo = models.CharField(max_length=120, blank=True)
    serie = models.CharField(max_length=120, unique=True)
    online = models.BooleanField(default=False)
    last_heartbeat = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.nome


class Camera(models.Model):
    hardware = models.OneToOneField(Hardware, on_delete=models.CASCADE, related_name="camera")
    localizacao = models.CharField(max_length=150, blank=True)
    ativo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Camera {self.hardware.nome}"


class StatusLog(models.Model):
    hardware = models.ForeignKey(Hardware, on_delete=models.CASCADE, related_name="status_logs")
    status = models.CharField(max_length=64)
    mensagem = models.CharField(max_length=255, blank=True)
    heartbeat_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.hardware.nome} - {self.status}"
