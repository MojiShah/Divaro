from rest_framework import status
from rest_framework.test import APITestCase

from django.urls import reverse


# Create your tests here.
class HealthAPITest(APITestCase):
    
    def setUp(self):
        self.url = reverse("ads:health")
        
    def test_health_status_code(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code,status.HTTP_200_OK)

    def test_health_response_data(self):
        response = self.client.get(self.url)
        self.assertEqual(response.data["status"],"ok")
        self.assertEqual(response.data["message"],"Divaro API is running")
        
    def test_health_post_not_allowed(self):
        response = self.client.post(self.url,{},format="json",)
        self.assertEqual(response.status_code,status.HTTP_405_METHOD_NOT_ALLOWED)
        
