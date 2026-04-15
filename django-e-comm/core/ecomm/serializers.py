from __future__ import annotations

from decimal import Decimal

from rest_framework import serializers

from .models import Category, Product


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]


class ProductSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True
    )
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "stock",
            "category",
            "category_id",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_name(self, value: str) -> str:
        cleaned_value = value.strip()
        if not cleaned_value:
            raise serializers.ValidationError(
                "Product name cannot be blank or only whitespace."
            )
        if len(cleaned_value) < 2:
            raise serializers.ValidationError(
                "Product name must be at least 2 characters long."
            )
        return cleaned_value

    def validate_price(self, value: Decimal) -> Decimal:
        if value <= Decimal("0.00"):
            raise serializers.ValidationError("Price must be greater than 0.")
        return value

    def validate_stock(self, value: int) -> int:
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative.")
        return value

    def validate(self, attrs: dict) -> dict:
        """
        Cross-field validation can go here.
        """
        price = attrs.get("price")
        stock = attrs.get("stock")

        if price is not None and stock is not None:
            if price > Decimal("1000000.00"):
                raise serializers.ValidationError(
                    {"price": "Price exceeds the allowed maximum."}
                )

        return attrs