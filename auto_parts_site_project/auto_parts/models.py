from django.db import models
from django.templatetags.static import static


class AutoPart(models.Model):
    CATEGORY_CHOICES = [
        ("engine", "Двигатель"),
        ("transmission", "Трансмиссия"),
        ("brakes", "Тормозная система"),
        ("suspension", "Подвеска"),
        ("electrical", "Электрика"),
        ("body", "Кузовные детали"),
    ]

    name = models.CharField(max_length=200)
    article = models.CharField(max_length=50)
    car_models = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_analog = models.BooleanField(default=False)
    manufacturer_article = models.CharField(max_length=100, blank=True, default="")
    image = models.ImageField(upload_to="parts_images/", null=True, blank=True)
    category = models.CharField(
        max_length=50, choices=CATEGORY_CHOICES, default="engine"
    )

    def __str__(self):
        return f"{self.name} ({self.article})"

    def get_image_url(self):
        if self.image and hasattr(self.image, "url"):
            return self.image.url
        return static("default-part.svg")
