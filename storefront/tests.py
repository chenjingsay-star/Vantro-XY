from pathlib import Path

from django.contrib.staticfiles import finders
from django.test import TestCase


class StorefrontTests(TestCase):
    def test_homepage_renders_reference_storefront(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "VANTRO — Curated Finds")
        self.assertContains(response, "DEMO STOREFRONT")
        self.assertContains(response, "SHOP THE VAULT")

    def test_product_photos_are_available_as_local_static_files(self):
        image_names = [
            "air-force-1.jpg",
            "beats-fit-pro.jpg",
            "essentials-hoodie.jpg",
            "jpg-ultra-male.webp",
            "moncler-beanie.jpg",
            "prada-symbole.jpg",
            "rabanne-1-million.jpg",
            "sp5der-hoodie.jpg",
            "valentino-coral-fantasy.jpg",
            "yeezy-slide.png",
        ]

        for image_name in image_names:
            with self.subTest(image=image_name):
                image_path = finders.find(
                    f"storefront/images/{image_name}"
                )
                self.assertIsNotNone(image_path)
                self.assertTrue(Path(image_path).is_file())
