from rest_framework.routers import DefaultRouter

from apps.equipamentos.views import HardwareViewSet

router = DefaultRouter()
router.register(r"", HardwareViewSet, basename="equipamentos")

urlpatterns = router.urls
