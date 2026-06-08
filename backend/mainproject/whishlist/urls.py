from rest_framework.routers import DefaultRouter
from .views import WishlistViewset
router= DefaultRouter()
router.register('whishlist',WishlistViewset)
urlpatterns = router.urls