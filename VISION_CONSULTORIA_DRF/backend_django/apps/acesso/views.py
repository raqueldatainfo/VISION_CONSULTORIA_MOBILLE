from django.utils.dateparse import parse_datetime
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.acesso.models import Pessoa, RegistroAcesso, TagRFID
from apps.acesso.serializers import PessoaSerializer, RegistroAcessoSerializer, TagRFIDSerializer


class PessoaViewSet(viewsets.ModelViewSet):
    """Endpoints para CRUD de pessoas e seus dados de acesso."""
    queryset = Pessoa.objects.all().order_by("id")
    serializer_class = PessoaSerializer


class TagRFIDViewSet(viewsets.ModelViewSet):
    """Endpoints para cadastro e leitura de tags RFID."""
    queryset = TagRFID.objects.all().order_by("id")
    serializer_class = TagRFIDSerializer


class RegistroAcessoViewSet(viewsets.ModelViewSet):
    """Endpoints para consultar registros de entrada e saída por data e tag."""
    queryset = RegistroAcesso.objects.all().order_by("-timestamp")
    serializer_class = RegistroAcessoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        tag_uid = self.request.query_params.get("tag")
        start = self.request.query_params.get("start_date")
        end = self.request.query_params.get("end_date")

        if tag_uid:
            queryset = queryset.filter(tag__uid=tag_uid)
        if start:
            start_date = parse_datetime(start) or start
            queryset = queryset.filter(timestamp__gte=start_date)
        if end:
            end_date = parse_datetime(end) or end
            queryset = queryset.filter(timestamp__lte=end_date)
        return queryset

    @action(detail=False, methods=["get"])
    def recent(self, request):
        """Retorna os últimos registros de acesso realizados."""
        queryset = self.get_queryset()[:20]
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
