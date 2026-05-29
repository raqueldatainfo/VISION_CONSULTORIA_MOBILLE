from rest_framework.routers import DefaultRouter

from apps.ambientes.views import AmbienteViewSet

router = DefaultRouter()
router.register(r"", AmbienteViewSet, basename="ambientes")

urlpatterns = router.urls
