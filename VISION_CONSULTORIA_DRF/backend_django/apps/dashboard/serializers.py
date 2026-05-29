from rest_framework import serializers

from apps.dashboard.models import HeatmapPoint, Indicador
from api.serializers import BaseModelSerializer


class IndicadorSerializer(BaseModelSerializer):
    class Meta:
        model = Indicador
        fields = ["id", "nome", "valor", "meta", "descricao", "created_at", "updated_at"]


class HeatmapPointSerializer(BaseModelSerializer):
    class Meta:
        model = HeatmapPoint
        fields = ["id", "label", "x", "y", "intensidade", "created_at", "updated_at"]


class DashboardSerializer(serializers.Serializer):
    kpis = IndicadorSerializer(many=True)
    heatmap = HeatmapPointSerializer(many=True)
