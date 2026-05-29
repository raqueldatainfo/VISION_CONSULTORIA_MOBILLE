from rest_framework import serializers

from api.serializers import BaseModelSerializer
from apps.equipamentos.models import Camera, Hardware, StatusLog


class StatusLogSerializer(BaseModelSerializer):
    class Meta:
        model = StatusLog
        fields = [
            "id",
            "status",
            "mensagem",
            "heartbeat_at",
            "created_at",
            "updated_at",
        ]


class CameraSerializer(BaseModelSerializer):
    class Meta:
        model = Camera
        fields = ["id", "localizacao", "ativo", "created_at", "updated_at"]


class HardwareSerializer(BaseModelSerializer):
    camera = CameraSerializer(read_only=True)
    ultimo_status = serializers.SerializerMethodField()

    class Meta:
        model = Hardware
        fields = [
            "id",
            "nome",
            "modelo",
            "serie",
            "online",
            "last_heartbeat",
            "camera",
            "ultimo_status",
            "created_at",
            "updated_at",
        ]

    def get_ultimo_status(self, obj):
        status = obj.status_logs.order_by("-heartbeat_at").first()
        if not status:
            return None
        return StatusLogSerializer(status).data
