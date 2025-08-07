from rest_framework import serializers
from .models import policy
class policySerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=policy
        fields='__all__'
