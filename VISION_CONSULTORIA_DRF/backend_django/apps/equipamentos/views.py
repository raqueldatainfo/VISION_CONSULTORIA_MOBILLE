from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.equipamentos.models import Hardware
from apps.equipamentos.serializers import HardwareSerializer


class HardwareViewSet(viewsets.ModelViewSet):
    """Endpoints para status de hardware, monitoramento de câmeras e heartbeat."""
    queryset = Hardware.objects.all().order_by("id")
    serializer_class = HardwareSerializer

    @action(detail=False, methods=["get"])
    def online(self, request):
        """Retorna o hardware que está online e offline."""
        hardwares = self.get_queryset()
        payload = [
            {
                "id": hw.id,
                "nome": hw.nome,
                "online": hw.online,
                "last_heartbeat": hw.last_heartbeat,
            }
            for hw in hardwares
        ]
        return Response(payload)

    @action(detail=True, methods=["post"])
    def heartbeat(self, request, pk=None):
        """Registra um heartbeat para equipamento e atualiza seu status."""
        hardware = self.get_object()
        hardware.online = True
        hardware.save()
        serializer = self.get_serializer(hardware)
        return Response(serializer.data, status=status.HTTP_200_OK)
