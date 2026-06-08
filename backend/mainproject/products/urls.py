from rest_framework.routers import DefaultRouter
from .views import ProductViewset,CategoryViewset
router= DefaultRouter()
router.register('products',ProductViewset)
router.register('category',CategoryViewset)
urlpatterns = router.urls

