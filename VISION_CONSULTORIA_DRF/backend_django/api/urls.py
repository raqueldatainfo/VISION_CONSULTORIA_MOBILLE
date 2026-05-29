from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("dashboard/", include("apps.dashboard.urls")),
    path("acesso/", include("apps.acesso.urls")),
    path("ambientes/", include("apps.ambientes.urls")),
    path("equipamentos/", include("apps.equipamentos.urls")),
    path("auditoria/", include("apps.auditoria.urls")),
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]
