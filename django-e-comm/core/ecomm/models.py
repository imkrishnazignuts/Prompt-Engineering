from __future__ import annotations

from decimal import Decimal
from typing import Any

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    """
    Basic category model for grouping products.
    """

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Categories"

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    """
    Product model for an e-commerce platform.
    """

    name = models.CharField(
        max_length=255,
        db_index=True,
        help_text="Product name shown to customers."
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
        help_text="Product selling price. Must be greater than 0."
    )
    stock = models.PositiveIntegerField(
        default=0,
        help_text="Available inventory count."
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
        help_text="Category this product belongs to."
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether the product is available for sale."
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["name"]),
            models.Index(fields=["category"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.category.name})"

    def clean(self) -> None:
        """
        Model-level validation.
        """
        errors: dict[str, Any] = {}

        if self.name and not self.name.strip():
            errors["name"] = "Product name cannot be blank or only whitespace."

        if self.price is not None and self.price <= Decimal("0.00"):
            errors["price"] = "Price must be greater than 0."

        if self.stock is not None and self.stock < 0:
            errors["stock"] = "Stock cannot be negative."

        if errors:
            raise ValidationError(errors)

    def save(self, *args: Any, **kwargs: Any) -> None:
        """
        Enforce full validation before saving.
        """
        self.full_clean()
        super().save(*args, **kwargs)