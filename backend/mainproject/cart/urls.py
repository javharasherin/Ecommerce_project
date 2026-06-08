from rest_framework.routers import DefaultRouter
from .views import CartViewset
router= DefaultRouter()
router.register('cart',CartViewset)
urlpatterns = router.urls