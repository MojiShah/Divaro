from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework import serializers,status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import (
    JSONParser,
    MultiPartParser,
    FormParser,
)

from drf_spectacular.utils import (
    extend_schema,
    OpenApiResponse,
)

from .models import Ad,AdImage
from .services import delete_file_after_commit
from .serializers import (
    AdListSerializer,
    AdDetailSerializer,
    AdImageSerializer,
    AdWriteSerializer,
    GalleryUploadSerializer
)

# Create your views here.

# ==================================================  API Health =================================================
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


# ================================================== ADS API  =================================================

class AdListCreateAPIView(APIView):
    parser_classes = [JSONParser,MultiPartParser,FormParser]

    @extend_schema(
        tags = ["Advertisements"],
        summary = "Get all advertisements",
        responses=  {200:AdListSerializer(many=True),}
    )
    
    def get(self,request):
        ads = Ad.objects.all()
        serializers = AdListSerializer(ads,many=True)
        return Response(serializers.data,status=status.HTTP_200_OK)
    
    @extend_schema(
        tags = ["Advertisements"],
        summary = "Create an advertisement",
        request = {"multipart/form-data" : AdWriteSerializer},
        responses = {
            201 : AdDetailSerializer,
            400 : OpenApiResponse(description="Invalid advertisement data"),
        },
    )
    
    def post(self,request):
        serializer = AdWriteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True,)
        ad = serializer.save()
        response_serializer = AdDetailSerializer(ad)
        return Response(response_serializer.data,status=status.HTTP_201_CREATED)
    
class AdDetailAPIView(APIView):
    parser_classes = [JSONParser,MultiPartParser,FormParser]
    @extend_schema(
        tags=["Advertisements"],
        summary="Get advertisement details",
        responses={
            200: AdDetailSerializer,
            404: OpenApiResponse(description="Advertisement not found"),
        }
    )
    
    def get(self,requst,pk):
        ad = get_object_or_404(
            Ad.objects.prefetch_related("images"),
            pk=pk
        )
        serializer = AdDetailSerializer(ad)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    @transaction.atomic
    def _update(self,request,pk,partial=False):
        ad = get_object_or_404(
            Ad.objects.select_for_update(),
            pk=pk,
        )
        old_image = ad.featured_image
        serializer = AdWriteSerializer(instance=ad,data=request.data,partial=partial)
        serializer.is_valid(raise_exception=True)
        updated_ad = serializer.save()
        if (old_image and old_image.name != updated_ad.featured_image.name):
            delete_file_after_commit(old_image)
            
        response_serializer = AdDetailSerializer(updated_ad)
        return Response(response_serializer.data,status=status.HTTP_200_OK)
    
    
    @extend_schema(
        tags=["Advertisements"],
        summary="Fully update an advertisement",
        request={"multipart/form-data":AdWriteSerializer},
        responses={
            200:AdDetailSerializer,
            400:OpenApiResponse(description="Invalid advertisement data"),
            404:OpenApiResponse(description="Advertisement not found"),
        },
    )
    
    def put(self,request,pk):
        return self._update(request,pk,partial=False)
    
    @extend_schema(
        tags=["Advertisements"],
        summary="Partially update an advertisement",
        request={
            "application/json": AdWriteSerializer,
            "multipart/form-data": AdWriteSerializer,
        },
        responses={
            200:AdDetailSerializer,
            400:OpenApiResponse(description="Invalid advertisement data"),
            404:OpenApiResponse(description="Advertisement not found"),
        }
    )
    
    def patch(self,request,pk):
        return self._update(request,pk,partial=True)
    
    @extend_schema(
        tags=["Advertisements"],
        summary="Delete an advertisement",
        responses={
            204:None,
            404:OpenApiResponse(description="Advertisement not found")
        },
    )
    
    @transaction.atomic
    def delete(self, request, pk):
        ad = get_object_or_404(
            Ad.objects.select_for_update(),
            pk=pk
        )
        delete_file_after_commit(ad.featured_image)
        for gallery_image in ad.images.all():
            delete_file_after_commit(gallery_image.image)
        
        ad.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ============================================== ADS GALLERY API  ===========================================
class AdImageCreateAPIView(APIView):
    parser_classes = [MultiPartParser,FormParser]
    
    @extend_schema(
        tags=["Gallery"],
        summary="Upload gallery images",
        request={"multipart/form-data": GalleryUploadSerializer,},
        responses={
            201:AdImageSerializer(many=True),
            400:OpenApiResponse(description="Invalid image data"),
            404:OpenApiResponse(description="Advertisement not found"),
        },
    )
    
    @transaction.atomic
    def post(self, request, pk):
        ad = get_object_or_404(
            Ad.objects.select_for_update(),
            pk=pk
        )
        serializer = GalleryUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        uploaded_images = serializer.validated_data["images"]
        created_images = []
        
        for image in uploaded_images:
            ad_image = AdImage.objects.create(ad=ad,image=image)
            created_images.append(ad_image)
        
        response_serializer = AdImageSerializer(created_images,many=True)
        return Response(response_serializer.data,status=status.HTTP_201_CREATED)


class AdImageDeleteAPIView(APIView):
    
    @extend_schema(
        tags=["Gallery"],
        summary="Delete a gallery image",
        responses={
            204:None,
            404:OpenApiResponse(description="Advertisement or image not found")
        },
    )
    
    @transaction.atomic
    def delete(self,request,pk,image_id):
        ad = get_object_or_404(
            Ad.objects.select_for_update(),
            pk=pk
        )
        gallery_image = get_object_or_404(AdImage,pk=image_id,ad=ad)
        delete_file_after_commit(gallery_image.image)
        gallery_image.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)




