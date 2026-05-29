from rest_framework import serializers

from api.serializers import BaseModelSerializer
from apps.acesso.models import Biometria, Pessoa, RegistroAcesso, TagRFID


class TagRFIDSerializer(BaseModelSerializer):
    class Meta:
        model = TagRFID
        fields = ["id", "uid", "descricao", "created_at", "updated_at"]


class BiometriaSerializer(BaseModelSerializer):
    class Meta:
        model = Biometria
        fields = ["id", "tipo", "valor_hash", "created_at", "updated_at"]


class PessoaSerializer(BaseModelSerializer):
    tags = TagRFIDSerializer(many=True, read_only=True)
    biometrias = BiometriaSerializer(many=True, read_only=True)

    class Meta:
        model = Pessoa
        fields = ["id", "nome", "email", "tags", "biometrias", "created_at", "updated_at"]


class RegistroAcessoSerializer(BaseModelSerializer):
    pessoa = PessoaSerializer(read_only=True)
    pessoa_id = serializers.PrimaryKeyRelatedField(
        queryset=Pessoa.objects.all(), write_only=True, required=False
    )
    tag = TagRFIDSerializer(read_only=True)
    tag_id = serializers.PrimaryKeyRelatedField(
        queryset=TagRFID.objects.all(), write_only=True, required=False
    )

    class Meta:
        model = RegistroAcesso
        fields = [
            "id",
            "pessoa",
            "pessoa_id",
            "tag",
            "tag_id",
            "timestamp",
            "status",
            "fonte",
            "criado_por",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):
        pessoa = validated_data.pop("pessoa_id", None)
        tag = validated_data.pop("tag_id", None)
        if pessoa is not None:
            validated_data["pessoa"] = pessoa
        if tag is not None:
            validated_data["tag"] = tag
        return super().create(validated_data)
