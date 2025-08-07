from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from rest_framework import viewsets
from .models import policy
from .serializers import policySerializer

class policyViewSet(viewsets.ModelViewSet):
  queryset= policy.objects.all()
  serializer_class=policySerializer