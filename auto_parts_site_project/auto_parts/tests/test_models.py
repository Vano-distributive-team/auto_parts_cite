from auto_parts.models import AutoPart
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase


class AutoPartModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Создаем тестовую запись
        AutoPart.objects.create(
            name="Test Part",
            article="TEST-001",
            car_models="Test Model 2010-2020",
            price=1000.00,
            category="engine",
        )

    def test_name_label(self):
        part = AutoPart.objects.get(article="TEST-001")
        field_label = part._meta.get_field("name").verbose_name
        self.assertEqual(field_label, "name")

    def test_category_choices(self):
        AutoPart.objects.get(article="TEST-001")
        self.assertIn(("engine", "Двигатель"), AutoPart.CATEGORY_CHOICES)

    def test_string_representation(self):
        part = AutoPart.objects.get(article="TEST-001")
        self.assertEqual(str(part), "Test Part (TEST-001)")

    def test_image_upload(self):
        image = SimpleUploadedFile(
            "test.jpg", b"file_content", content_type="image/jpeg"
        )
        part = AutoPart.objects.create(
            name="Part with Image",
            article="IMG-001",
            car_models="Test",
            price=500.00,
            image=image,
            category="body",
        )
        self.assertTrue(part.image.name.startswith("parts_images/"))

        part.image.delete()

    def test_default_values(self):
        part = AutoPart.objects.create(
            name="Default Test", article="DEF-001", car_models="Test", price=500.00
        )
        self.assertFalse(part.is_analog)
        self.assertEqual(part.category, "engine")
        self.assertEqual(part.manufacturer_article, "")
