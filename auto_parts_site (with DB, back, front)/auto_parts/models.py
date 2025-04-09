from django.db import models

class AutoPart(models.Model):
    name = models.CharField(max_length=200)
    article = models.CharField(max_length=50)
    car_models = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_analog = models.BooleanField(default=False)
    manufacturer_article = models.CharField(max_length=100, blank=True, default='')
    image = models.ImageField(upload_to='parts_images/', null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.article})"
