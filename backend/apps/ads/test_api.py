from tempfile import TemporaryDirectory

from django.urls import reverse
from django.test import override_settings
from django.core.files.uploadedfile import SimpleUploadedFile

from rest_framework import status
from rest_framework.test import APITestCase

from .models import Ad,AdImage
from .test_models import create_test_image

class AdAPITest(APITestCase):
    
    def setUp(self):
        # Isolated media storage
        self.temp_media = TemporaryDirectory()
        self.addCleanup(self.temp_media.cleanup)
        media_settings = override_settings(MEDIA_ROOT=self.temp_media.name)
        media_settings.enable()
        self.addCleanup(media_settings.disable)
        
        # Sample advertisement
        self.ad = Ad.objects.create(
            title="Sony WH-1000XM5",
            description="Wireless headphones",
            price=18000000,
            featured_image=create_test_image("cover.jpg"),
        )
        
        # URLs
        self.list_url = reverse("ads:ad-list")
        self.detail_url = reverse("ads:ad-detail",kwargs={"pk": self.ad.pk},)
        self.gallery_url = reverse("ads:ad-image-create",kwargs={"pk": self.ad.pk},)
        
    # Test 1
    def test_list_ads(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertEqual(len(response.data),1,)
        self.assertEqual(response.data[0]["title"],self.ad.title)
        self.assertNotIn("images",response.data[0])
        self.assertNotIn("description",response.data[0])
        
    # Test 2
    def test_get_ad_detail(self):
        AdImage.objects.create(
            ad=self.ad,
            image = create_test_image("WH1000XM5-01.webp")
        )
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertEqual(response.data["id"],self.ad.pk)
        self.assertEqual(response.data["description"],self.ad.description)
        self.assertEqual(len(response.data["images"]),1)
    
    # Test 3
    def test_ad_not_found(self):
        url = reverse("ads:ad-detail",kwargs={"pk":999999})
        response = self.client.get(url)
        self.assertEqual(response.status_code,status.HTTP_404_NOT_FOUND)
    
    # Test 4
    def test_create_ad(self):
        data = {
            "title": "MacBook Air",
            "description": "Apple laptop",
            "price": 58000000,
            "featured_image": create_test_image("macbook.jpg"),
        }
        
        response = self.client.post(self.list_url,data,format="multipart")
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)
        self.assertEqual(Ad.objects.count(),2)
        new_ad = Ad.objects.get(pk=response.data["id"])
        self.assertEqual(new_ad.title,"MacBook Air")
        self.assertTrue(new_ad.featured_image.storage.exists(new_ad.featured_image.name))
        
    # Test 5
    def test_create_ad_with_negative_price(self):
        data = {
            "title": "Invalid ad",
            "description": "Invalid price",
            "price": -5000,
            "featured_image": create_test_image(),
        }
        response = self.client.post(self.list_url,data,format="multipart",)
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
        self.assertIn("price",response.data)
        self.assertEqual(Ad.objects.count(),1)

    # Test 6
    def test_create_ad_with_invalid_image(self):
        invalid_image = SimpleUploadedFile(
            "fake.jpg",
            b"This is not a real image",
            content_type="image/jpeg",
        )
        
        data = {
            "title": "Invalid image ad",
            "description": "Invalid file",
            "price": 1000000,
            "featured_image": invalid_image,
        }
        
        response = self.client.post(self.list_url,data,format="multipart",)
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
        self.assertIn("featured_image",response.data)
        self.assertEqual(Ad.objects.count(),1)
        
    # Test 7
    def test_patch_ad_price(self):
        response = self.client.patch(
            self.detail_url,
            {"price": 16000000},
            format="json",
        )
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.ad.refresh_from_db()
        self.assertEqual(self.ad.price,16000000)
        self.assertEqual(self.ad.title,"Sony WH-1000XM5",)
        
    # Test 8
    def test_put_requires_all_fields(self):
        response = self.client.put(
            self.detail_url,
            {"price": 15000000},
            format="multipart",
        )
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
        self.assertIn("title",response.data,)
        self.assertIn("featured_image",response.data,)

    #Test 9
    def test_put_replaces_featured_image(self):
        old_name = self.ad.featured_image.name
        storage = self.ad.featured_image.storage
        data = {
            "title": "Updated Sony Headphones",
            "description": "Updated description",
            "price": 17000000,
            "featured_image": create_test_image("new-cover.jpg"),
        }
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.put(self.detail_url,data,format="multipart")
        
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.ad.refresh_from_db()
        self.assertNotEqual(self.ad.featured_image.name,old_name)
        self.assertTrue(storage.exists(self.ad.featured_image.name))
        self.assertEqual(self.ad.price,17000000)
        
    # Test 10
    def test_upload_multiple_gallery_images(self):
        data = {
            "images": [
                create_test_image("gallery-1.jpg","blue",),
                create_test_image("gallery-2.jpg","green",),
            ],
        }
        response = self.client.post(self.gallery_url,data,format="multipart")
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)
        self.assertEqual(len(response.data),2)
        self.assertEqual(self.ad.images.count(),2)

    #Test 11
    def test_gallery_upload_rejects_invalid_image(self):
        data = {
            "images": [
                create_test_image("valid.jpg"),
                SimpleUploadedFile(
                    "invalid.jpg",
                    b"Invalid file content",
                    content_type="image/jpeg",
                ),
            ],
        }
        response = self.client.post(self.gallery_url,data,format="multipart")
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
        self.assertEqual(self.ad.images.count(),0)

    # Test 12
    def test_delete_gallery_image(self):
        gallery = AdImage.objects.create(
            ad = self.ad,
            image = create_test_image("gallery.jpg")
        )
        image_id = gallery.pk
        file_name = gallery.image.name
        storage = gallery.image.storage

        url = reverse(
            "ads:ad-image-delete",
            kwargs={
                "pk":self.ad.pk,
                "image_id":image_id
            }
        )
        
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.delete(url)
        
        self.assertEqual(response.status_code,status.HTTP_204_NO_CONTENT)
        self.assertFalse(AdImage.objects.filter(pk=image_id).exists())
        self.assertFalse(storage.exists(file_name))
        self.assertTrue(Ad.objects.filter(pk=self.ad.pk).exists())

    # Test 13
    def test_cannot_delete_image_from_another_ad(self):
        another_ad = Ad.objects.create(
            title="MacBook",
            description="Apple laptop",
            price=58000000,
            featured_image=create_test_image("macbookjpg"),
        )
        gallery = AdImage.objects.create(
            ad=another_ad,
            image=create_test_image("macbook-gallery.jpg"),
        )
        
        url = reverse(
            "ads:ad-image-delete",
            kwargs={
                "pk": self.ad.pk,
                "image_id": gallery.pk,
            },
        )
        
        response =self.client.delete(url)
        self.assertEqual(response.status_code,status.HTTP_404_NOT_FOUND)
        self.assertTrue(AdImage.objects.filter(pk=gallery.pk).exists())
        
    # Test 14
    def test_delete_ad_and_related_files(self):
        gallery = AdImage.objects.create(
            ad=self.ad,
            image=create_test_image("gallery.jpg"),
        )
        featured_name = self.ad.featured_image.name
        featured_storage = self.ad.featured_image.storage
        gallery_name = gallery.image.name
        gallery_storage = gallery.image.storage
        ad_id = self.ad.pk

        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.delete(self.detail_url)
        
        self.assertEqual(response.status_code,status.HTTP_204_NO_CONTENT)
        self.assertFalse(Ad.objects.filter(pk=ad_id).exists())
        self.assertFalse(AdImage.objects.filter(ad_id=ad_id).exists())
        self.assertFalse(featured_storage.exists(featured_name))
        self.assertFalse(gallery_storage.exists(gallery_name))
        
        

    



