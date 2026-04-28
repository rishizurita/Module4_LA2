from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import StudentRecord
from .serializers import StudentRecordSerializer
from django.http import JsonResponse
from django_ratelimit.decorators import ratelimit


@ratelimit(key='ip', rate='5/m', block=True)
def test_rate(request):
    return JsonResponse({"message": "Request successful"})

class StudentRecordViewSet(ModelViewSet):
    queryset = StudentRecord.objects.all()
    serializer_class = StudentRecordSerializer
    permission_classes = [IsAuthenticated]