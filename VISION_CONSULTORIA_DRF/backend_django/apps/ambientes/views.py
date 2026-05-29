from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.ambientes.models import Ambiente
from apps.ambientes.serializers import AmbienteSerializer


class AmbienteViewSet(viewsets.ModelViewSet):
    """Endpoints para consulta de ambientes, lotação atual e vagas livres."""
    queryset = Ambiente.objects.all().order_by("id")
    serializer_class = AmbienteSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        return context

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def status(self, request):
        """Retorna o status atual dos ambientes com vagas livres e lotação."""
        ambientes = self.get_queryset()
        payload = [
            {
                "id": ambiente.id,
                "nome": ambiente.nome,
                "lotacao_atual": ambiente.lotacao_atual(),
                "vagas_livres": ambiente.vagas_livres(),
            }
            for ambiente in ambientes
        ]
        return Response(payload)
