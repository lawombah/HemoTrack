from rest_framework import serializers
from .models import Donneur
class DonneurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donneur
        fields = '__all__'