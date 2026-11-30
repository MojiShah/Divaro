from rest_framework import serializers,status
from rest_framework.views import APIView
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema

# Create your views here.
class HealthResponseSerializer(serializers.Serializer):
    status = serializers.CharField()
    message = serializers.CharField()

class HealthAPIView(APIView):
    @extend_schema(
        tags=["System"],
        responses={200: HealthResponseSerializer},
    )
    
    def get(self,request):
        return Response(
            {
                "status": "ok",
                "message": "Divaro API is running",
            }
            ,status=status.HTTP_200_OK
        )
