from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Category, Product


class ProductModelTestCase(TestCase):
    def setUp(self) -> None:
        self.category = Category.objects.create(
            name="Electronics",
            slug="electronics",
        )

    def test_product_creation_success(self) -> None:
        product = Product.objects.create(
            name="Wireless Mouse",
            price=Decimal("29.99"),
            stock=10,
            category=self.category,
            is_active=True,
        )

        self.assertIsNotNone(product.id)
        self.assertEqual(product.name, "Wireless Mouse")
        self.assertEqual(product.price, Decimal("29.99"))
        self.assertEqual(product.stock, 10)
        self.assertEqual(product.category, self.category)
        self.assertTrue(product.is_active)

    def test_product_price_should_not_be_negative(self) -> None:
        product = Product(
            name="Invalid Product",
            price=Decimal("-10.00"),
            stock=5,
            category=self.category,
            is_active=True,
        )

        with self.assertRaises(ValidationError) as context:
            product.full_clean()

        self.assertIn("price", context.exception.message_dict)