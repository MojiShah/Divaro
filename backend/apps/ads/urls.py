from django.urls import path
from .views import HealthAPIView

app_name = "ads"

urlpatterns = [
    path("health/",HealthAPIView.as_view(),name="health",),
]
