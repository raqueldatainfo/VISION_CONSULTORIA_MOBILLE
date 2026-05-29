from rest_framework import viewsets

from apps.auditoria.models import AuditLog
from apps.auditoria.serializers import AuditLogSerializer


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    """Endpoint somente leitura para registros de auditoria com filtro por módulo."""
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        modulo = self.request.query_params.get("modulo")
        if modulo:
            queryset = queryset.filter(tabela__icontains=modulo)
        return queryset
