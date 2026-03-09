from rest_framework import viewsets
from .models import Donneur
from .serializers import DonneurSerializer

class DonneurViewSet(viewsets.ModelViewSet):
    queryset = Donneur.objects.all()
    serializer_class = DonneurSerializer