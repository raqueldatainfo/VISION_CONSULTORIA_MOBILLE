from rest_framework import serializers

from api.serializers import BaseModelSerializer
from apps.ambientes.models import Ambiente, LoteOcupacao, VagaEstacionamento


class VagaEstacionamentoSerializer(BaseModelSerializer):
    class Meta:
        model = VagaEstacionamento
        fields = [
            "id",
            "identificador",
            "ocupada",
            "reservado",
            "created_at",
            "updated_at",
        ]


class LoteOcupacaoSerializer(BaseModelSerializer):
    disponibilidade = serializers.IntegerField(read_only=True)

    class Meta:
        model = LoteOcupacao
        fields = [
            "id",
            "nome",
            "capacidade",
            "ocupacao_atual",
            "disponibilidade",
            "created_at",
            "updated_at",
        ]


class AmbienteSerializer(BaseModelSerializer):
    vagas = VagaEstacionamentoSerializer(many=True, read_only=True)
    lotes = LoteOcupacaoSerializer(many=True, read_only=True)
    vagas_livres = serializers.IntegerField(read_only=True)
    lotacao_atual = serializers.IntegerField(read_only=True)

    class Meta:
        model = Ambiente
        fields = [
            "id",
            "nome",
            "descricao",
            "capacidade_total",
            "vagas_livres",
            "lotacao_atual",
            "vagas",
            "lotes",
            "created_at",
            "updated_at",
        ]
