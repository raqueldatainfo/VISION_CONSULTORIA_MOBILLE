from api.serializers import BaseModelSerializer
from apps.auditoria.models import AuditLog


class AuditLogSerializer(BaseModelSerializer):
    class Meta:
        model = AuditLog
        fields = [
            "id",
            "user",
            "acao",
            "tabela",
            "registro_id",
            "diff",
            "timestamp",
            "created_at",
            "updated_at",
        ]
