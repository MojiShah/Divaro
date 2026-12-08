from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase
from PIL import Image

from .serializers import GalleryUploadSerializer, MAX_IMAGE_SIZE


class UploadRulesTests(SimpleTestCase):
    def test_decodable_but_unsupported_or_oversized_files(self):
        for fmt, padding in [("GIF", 0), ("PNG", MAX_IMAGE_SIZE)]:
            with self.subTest(fmt=fmt):
                data = BytesIO()
                Image.new("RGB", (4, 4)).save(data, format=fmt)
                upload = SimpleUploadedFile(f"sample.{fmt.lower()}", data.getvalue() + bytes(padding))
                serializer = GalleryUploadSerializer(data={"images": [upload]})
                self.assertFalse(serializer.is_valid())
                self.assertIn("images", serializer.errors)
