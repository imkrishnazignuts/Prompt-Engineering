from __future__ import annotations

from typing import Any

from django.db import IntegrityError
from django.http import Http404
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.exceptions import ValidationError

from .models import Product
from .serializers import ProductSerializer


class ProductListCreateAPIView(ListCreateAPIView):
    """
    Handles:
    - GET    /api/products/       -> list all products
    - POST   /api/products/       -> create a new product
    """

    queryset = Product.objects.select_related("category").all()
    serializer_class = ProductSerializer

    def list(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Custom structured response for GET /api/products/
        """
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        return Response(
            {
                "success": True,
                "message": "Products fetched successfully.",
                "count": len(serializer.data),
                "data": serializer.data,
                "errors": None,
            },
            status=status.HTTP_200_OK,
        )

    def create(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Custom structured response for POST /api/products/
        """
        serializer = self.get_serializer(data=request.data)

        try:
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)

            return Response(
                {
                    "success": True,
                    "message": "Product created successfully.",
                    "data": serializer.data,
                    "errors": None,
                },
                status=status.HTTP_201_CREATED,
            )

        except ValidationError as exc:
            return Response(
                {
                    "success": False,
                    "message": "Validation failed.",
                    "data": None,
                    "errors": exc.detail,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except IntegrityError:
            return Response(
                {
                    "success": False,
                    "message": "Database integrity error occurred.",
                    "data": None,
                    "errors": {
                        "non_field_errors": ["Could not save the product due to a database constraint."]
                    },
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

    def perform_create(self, serializer: ProductSerializer) -> None:
        """
        Save the serializer instance.
        Keeping this method separate makes customization easier later.
        """
        serializer.save()


class ProductRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    """
    Handles:
    - GET       /api/products/<id>/     -> retrieve one product
    - PUT       /api/products/<id>/     -> full update
    - PATCH     /api/products/<id>/     -> partial update
    - DELETE    /api/products/<id>/     -> delete product
    """

    queryset = Product.objects.select_related("category").all()
    serializer_class = ProductSerializer

    def get_object(self) -> Product:
        """
        Override get_object so we can give a clean 404 handling.
        """
        try:
            return Product.objects.select_related("category").get(pk=self.kwargs["pk"])
        except Product.DoesNotExist as exc:
            raise Http404("Product not found.") from exc

    def retrieve(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Custom structured response for GET /api/products/<id>/
        """
        try:
            product = self.get_object()
            serializer = self.get_serializer(product)

            return Response(
                {
                    "success": True,
                    "message": "Product fetched successfully.",
                    "data": serializer.data,
                    "errors": None,
                },
                status=status.HTTP_200_OK,
            )

        except Http404:
            return Response(
                {
                    "success": False,
                    "message": "Product not found.",
                    "data": None,
                    "errors": {"product": ["No product exists with the given ID."]},
                },
                status=status.HTTP_404_NOT_FOUND,
            )

    def update(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Handles both PUT and PATCH requests.
        PUT   -> full update
        PATCH -> partial update
        """
        partial = kwargs.pop("partial", False)

        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=partial)
            serializer.is_valid(raise_exception=True)
            self.perform_update(serializer)

            return Response(
                {
                    "success": True,
                    "message": "Product updated successfully.",
                    "data": serializer.data,
                    "errors": None,
                },
                status=status.HTTP_200_OK,
            )

        except Http404:
            return Response(
                {
                    "success": False,
                    "message": "Product not found.",
                    "data": None,
                    "errors": {"product": ["No product exists with the given ID."]},
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except ValidationError as exc:
            return Response(
                {
                    "success": False,
                    "message": "Validation failed.",
                    "data": None,
                    "errors": exc.detail,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except IntegrityError:
            return Response(
                {
                    "success": False,
                    "message": "Database integrity error occurred.",
                    "data": None,
                    "errors": {
                        "non_field_errors": ["Could not update the product due to a database constraint."]
                    },
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

    def partial_update(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        PATCH request handler.
        Calls update() with partial=True.
        """
        kwargs["partial"] = True
        return self.update(request, *args, **kwargs)

    def perform_update(self, serializer: ProductSerializer) -> None:
        """
        Save updated serializer instance.
        """
        serializer.save()

    def destroy(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Custom structured response for DELETE /api/products/<id>/
        """
        try:
            instance = self.get_object()
            self.perform_destroy(instance)

            return Response(
                {
                    "success": True,
                    "message": "Product deleted successfully.",
                    "data": None,
                    "errors": None,
                },
                status=status.HTTP_200_OK,
            )

        except Http404:
            return Response(
                {
                    "success": False,
                    "message": "Product not found.",
                    "data": None,
                    "errors": {"product": ["No product exists with the given ID."]},
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except IntegrityError:
            return Response(
                {
                    "success": False,
                    "message": "Database integrity error occurred.",
                    "data": None,
                    "errors": {
                        "non_field_errors": ["Could not delete the product due to related protected records."]
                    },
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

    def perform_destroy(self, instance: Product) -> None:
        """
        Delete the product instance.
        """
        instance.delete()