from django.urls import path, include
from . import views
from . views import policyViewSet
from  rest_framework import routers
router=routers.DefaultRouter()
router.register(r'policy',viewset=policyViewSet)
urlpatterns = [
    path('policy',include(router.urls)),
]