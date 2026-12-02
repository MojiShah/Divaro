from io import BytesIO
from tempfile import TemporaryDirectory

from PIL import Image

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError,transaction
from django.test import TestCase,override_settings

from .models import Ad,AdImage

def create_test_image(name="test.jpg",color="red"):
    buffer = BytesIO()
    image = Image.new("RGB",(100,100),color=color)
    image.save(buffer,format="JPEG")

    return SimpleUploadedFile(name=name,content=buffer.getvalue(),content_type="image/jpeg")

class AdModelTest(TestCase):
    
    def setUp(self):
        
        # Temporary media directory
        self.temp_media = TemporaryDirectory()
        self.addCleanup(self.temp_media.cleanup)
        
        # Override MEDIA_ROOT during tests
        media_setting = override_settings(MEDIA_ROOT=self.temp_media.name)
        media_setting.enable()
        self.addCleanup(media_setting.disable)
        
        # Create a sample advertisement
        self.ad = Ad.objects.create(
            title="Sony WH-1000XM5",
            description="Wireless headphones",
            price=18000000,
            featured_image=create_test_image(name="WH1000XM5-01.webp"),
        )
        
    # Test 1
    def test_create_ad(self):
        self.assertIsNotNone(self.ad.pk)
        self.assertEqual(self.ad.title,"Sony WH-1000XM5")
        self.assertEqual(self.ad.price,18000000,)
        self.assertIsNotNone(self.ad.created_at)
        self.assertIsNotNone(self.ad.updated_at)
        self.assertEqual(str(self.ad),"Sony WH-1000XM5")
        
    # Test 2
    def test_featured_image_upload(self):
        self.assertTrue(self.ad.featured_image.name.startswith("ads/featured/"))
        self.assertTrue(self.ad.featured_image.storage.exists(self.ad.featured_image.name))
        self.assertTrue(self.ad.featured_image.url.startswith("/media/ads/featured/"))
        
    # Test 3
    def test_gallery_image_relationship(self):
        image1 = AdImage.objects.create(
            ad = self.ad,
            image = create_test_image("gallery-1.jpg","blue"),
        )
        image2 = AdImage.objects.create(
            ad = self.ad,
            image = create_test_image("gallery-2.jpg","green")
        )
        self.assertEqual(self.ad.images.count(),2)
        self.assertEqual(list(self.ad.images.all()),[image1, image2])
        self.assertTrue(image1.image.storage.exists(image1.image.name))
        
    # Test 4
    def test_ad_without_gallery_images(self):
        self.assertEqual(self.ad.images.count(),0)
        self.assertTrue(bool(self.ad.featured_image))
        
    # Test 5    
    def test_cascade_delete(self):
        AdImage.objects.create(
            ad = self.ad,
            image = create_test_image("WH1000XM5-02.webp"),
        )
        AdImage.objects.create(
            ad = self.ad,
            image = create_test_image("WH1000XM5-03.webp")
        )
        ad_id = self.ad.pk
        self.ad.delete()
        self.assertFalse(Ad.objects.filter(pk=ad_id).exists())
        self.assertFalse(AdImage.objects.filter(ad_id=ad_id).exists())
        
    # Test 6
    def test_ad_ordering(self):
        newer_ad = Ad.objects.create(
            title="لپ تاپ",
            description="لپ تاپ را هر جا همراه خود ببرید.",
            price=46000,
            featured_image=create_test_image("laptop.webp"),
        )
        ads = list(Ad.objects.all())
        self.assertEqual(ads,[newer_ad,self.ad])
        
    #Test 7
    def test_negative_price_is_rejected(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Ad.objects.filter(pk=self.ad.pk).update(price=-1000)
                
        self.ad.refresh_from_db()
        self.assertEqual(self.ad.price,18000000)
        
    #Test 8
    def test_featured_image_is_required(self):
        invalid_ad = Ad(
            title="Invalid advertisement",
            description="Advertisement without image",
            price=1000000,
        )
        
        with self.assertRaises(ValidationError) as context:
            invalid_ad.full_clean()
            
        self.assertIn("featured_image",context.exception.message_dict)

