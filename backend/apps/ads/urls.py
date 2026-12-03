from django.urls import path
from .views import (
    HealthAPIView,
    AdListCreateAPIView,
    AdDetailAPIView,
    AdImageCreateAPIView,
    AdImageDeleteAPIView
)

app_name = "ads"

urlpatterns = [
    path("health/",HealthAPIView.as_view(),name="health",),
    path("ads/",AdListCreateAPIView.as_view(),name="ad-list",),
    path("ads/<int:pk>/",AdDetailAPIView.as_view(),name="ad-detail",),
    path("ads/<int:pk>/images/",AdImageCreateAPIView.as_view(),name="ad-image-create",),
    path("ads/<int:pk>/images/<int:image_id>/",AdImageDeleteAPIView.as_view(),name="ad-image-delete",),
]
