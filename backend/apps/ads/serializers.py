from rest_framework import serializers
from .models import Ad,AdImage

#Image Validation Settings
MAX_IMAGE_SIZE = 5*1024*1024
ALLOWED_IMAGE_FORMATS = {"JPEG","PNG","WEBP"}
MAX_PRICE = 9_007_199_254_740_991

def validate_uploaded_image(image):
    
    if image.size > MAX_IMAGE_SIZE:
        return serializers.ValidationError("Image size must not exceed 5 MB.")
    
    if image.image.format not in ALLOWED_IMAGE_FORMATS:
        return serializers.ValidationError( "Only JPEG, PNG and WEBP images are allowed.")
    
    return image

# 1. Gallery image serializer
class AdImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdImage
        fields = ("id","image","created_at")
        read_only_fields = fields


# 2. Advertisement list serializer
class AdListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ad
        fields = ("id","title","price","featured_image","created_at")
        read_only_fields = fields


# 3. Advertisement detail serializer
class AdDetailSerializer(serializers.ModelSerializer):
    images = AdImageSerializer(many=True,read_only=True)
    class Meta:
        model = Ad
        fields = ("id","title","description","price","featured_image","images","created_at","updated_at")
        read_only_fields = fields


# 4. Advertisement write serializer
class AdWriteSerializer(serializers.ModelSerializer):
    price = serializers.IntegerField(min_value=0,max_value=MAX_PRICE)
    featured_image = serializers.ImageField(validators = [validate_uploaded_image])
    
    class Meta:
        model = Ad
        fields = ("title","description","price","featured_image",)


# 5. Multiple gallery images upload serializer
class GalleryUploadSerializer(serializers.Serializer):
    images = serializers.ListField(
        child = serializers.ImageField(validators=[validate_uploaded_image]),
        allow_empty = False,
        max_length = 5,
        write_only = True
    )
