from rest_framework.routers import DefaultRouter

from apps.auditoria.views import AuditLogViewSet

router = DefaultRouter()
router.register(r"", AuditLogViewSet, basename="auditoria")

urlpatterns = router.urls
