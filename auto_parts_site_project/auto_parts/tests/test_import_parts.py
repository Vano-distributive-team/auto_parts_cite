from io import StringIO

from auto_parts.models import AutoPart
from django.core.management import call_command
from django.test import TestCase


# Тесты для import_parts.py
class ImportPartsCommandTest(TestCase):
    def test_command_output(self):
        out = StringIO()
        call_command("import_parts", stdout=out)
        self.assertIn("Data imported successfully", out.getvalue())

    def test_parts_created(self):
        before = AutoPart.objects.count()
        self.assertEqual(before, 0)
        call_command("import_parts")
        self.assertNotEqual(AutoPart.objects.count(), before)

    def test_categorize_part_method(self):
        from auto_parts.management.commands.import_parts import Command

        cmd = Command()

        # Тест категоризации по названию
        self.assertEqual(cmd.categorize_part("Двигатель тест", "TEST"), "engine")
        self.assertEqual(
            cmd.categorize_part("Трансмиссия тест", "TEST"), "transmission"
        )
        self.assertEqual(cmd.categorize_part("Тормозной тест", "TEST"), "brakes")

        # Тест категоризации по артикулу
        self.assertEqual(cmd.categorize_part("Тест", "ENG-123"), "engine")
        self.assertEqual(cmd.categorize_part("Тест", "TR-123"), "transmission")
        self.assertEqual(cmd.categorize_part("Тест", "BOD-123"), "body")

        # Тест категории по умолчанию
        self.assertEqual(cmd.categorize_part("Тест", "UNKNOWN"), "engine")

    def test_part_data_integrity(self):
        call_command("import_parts")
        part = AutoPart.objects.first()
        self.assertIsNotNone(part.name)
        self.assertIsNotNone(part.article)
        self.assertIsNotNone(part.car_models)
        self.assertGreater(part.price, 0)
        self.assertIn(part.category, dict(AutoPart.CATEGORY_CHOICES).keys())
