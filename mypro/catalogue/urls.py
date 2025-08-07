from django.urls import include, path
from rest_framework import routers
from .views import ProductViewSet

router=routers.DefaultRouter()
router.register(r'Product',viewset=ProductViewSet)
urlpatterns=[
    path('',include(router.urls)),
]