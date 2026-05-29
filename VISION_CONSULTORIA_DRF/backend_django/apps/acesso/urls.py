from rest_framework.routers import DefaultRouter

from apps.acesso.views import PessoaViewSet, RegistroAcessoViewSet, TagRFIDViewSet

router = DefaultRouter()
router.register(r"pessoas", PessoaViewSet)
router.register(r"tags", TagRFIDViewSet)
router.register(r"registros", RegistroAcessoViewSet)

urlpatterns = router.urls
