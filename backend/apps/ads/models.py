from django.db import models

# Create your models here.
class Ad(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.PositiveBigIntegerField()
    featured_image = models.ImageField(upload_to="ads/featured/",max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at", "-id"]
        
    def __str__(self):
        return self.title
    
class AdImage(models.Model):
    ad = models.ForeignKey(Ad,on_delete=models.CASCADE,related_name="images")
    image = models.ImageField(upload_to="ads/gallery/",max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["id"]
        
    def __str__(self):
        return f"{self.ad.title} - Image {self.pk}"
