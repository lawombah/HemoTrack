from rest_framework import routers
from .views import DonneurViewSet

router = routers.DefaultRouter()
router.register(r'donneurs', DonneurViewSet)

urlpatterns = router.urls