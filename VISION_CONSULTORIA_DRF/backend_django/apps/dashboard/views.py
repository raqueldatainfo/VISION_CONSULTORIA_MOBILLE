from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.dashboard.models import HeatmapPoint, Indicador
from apps.dashboard.serializers import DashboardSerializer, HeatmapPointSerializer, IndicadorSerializer


class DashboardViewSet(viewsets.ReadOnlyModelViewSet):
    """Endpoint para listagem de KPIs e consulta de heatmap de métricas."""

    queryset = Indicador.objects.all().order_by("id")
    serializer_class = IndicadorSerializer

    def list(self, request, *args, **kwargs):
        indicadores = Indicador.objects.all().order_by("id")
        heatmap = HeatmapPoint.objects.all().order_by("id")
        serializer = DashboardSerializer(
            {
                "kpis": indicadores,
                "heatmap": heatmap,
            },
            context={"request": request},
        )
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def heatmap(self, request):
        """Retorna todos os pontos de heatmap para visualização móvel."""
        queryset = HeatmapPoint.objects.all().order_by("id")
        serializer = HeatmapPointSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
