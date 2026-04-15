# E-Commerce Product API Documentation

## Overview
This documentation describes the Product API endpoints for the e-commerce platform. The API allows developers to create, retrieve, update, delete, and list products.

**Base URL**

```text
/api/products/
```

**Content Type**

```text
application/json
```

---

## Response Format
All endpoints return a structured JSON response.

```json
{
  "success": true,
  "message": "Human readable message",
  "data": {},
  "errors": null
}
```

---

# Product Object

| Field | Type | Required | Description |
|---|---|---|---|
| id | integer | No | Auto-generated product ID |
| name | string | Yes | Product name |
| price | string(decimal) | Yes | Product price |
| stock | integer | Yes | Available inventory |
| category_id | integer | Yes (write) | Existing category ID |
| category | object | Read only | Category details |
| is_active | boolean | No | Product active status |
| created_at | datetime | No | Created timestamp |
| updated_at | datetime | No | Updated timestamp |

---

# Endpoints

## 1. List Products
Fetch all products.

### Request
```http
GET /api/products/
```

### Sample Response
```json
{
  "success": true,
  "message": "Products fetched successfully.",
  "count": 2,
  "data": [
    {
      "id": 1,
      "name": "Wireless Mouse",
      "price": "29.99",
      "stock": 100,
      "category": {
        "id": 1,
        "name": "Electronics",
        "slug": "electronics"
      },
      "is_active": true,
      "created_at": "2026-04-15T12:00:00Z",
      "updated_at": "2026-04-15T12:00:00Z"
    }
  ],
  "errors": null
}
```

---

## 2. Create Product
Create a new product.

### Request
```http
POST /api/products/
```

### Request Body
```json
{
  "name": "Wireless Mouse",
  "price": "29.99",
  "stock": 100,
  "category_id": 1,
  "is_active": true
}
```

### Sample Response
```json
{
  "success": true,
  "message": "Product created successfully.",
  "data": {
    "id": 1,
    "name": "Wireless Mouse",
    "price": "29.99",
    "stock": 100,
    "category": {
      "id": 1,
      "name": "Electronics",
      "slug": "electronics"
    },
    "is_active": true,
    "created_at": "2026-04-15T12:00:00Z",
    "updated_at": "2026-04-15T12:00:00Z"
  },
  "errors": null
}
```

### Validation Error Example
```json
{
  "success": false,
  "message": "Validation failed.",
  "data": null,
  "errors": {
    "price": ["Price must be greater than 0."]
  }
}
```

---

## 3. Retrieve Product
Fetch a single product by ID.

### Request
```http
GET /api/products/{id}/
```

### Sample Response
```json
{
  "success": true,
  "message": "Product fetched successfully.",
  "data": {
    "id": 1,
    "name": "Wireless Mouse",
    "price": "29.99",
    "stock": 100,
    "category": {
      "id": 1,
      "name": "Electronics",
      "slug": "electronics"
    },
    "is_active": true,
    "created_at": "2026-04-15T12:00:00Z",
    "updated_at": "2026-04-15T12:00:00Z"
  },
  "errors": null
}
```

---

## 4. Update Product (Full)
Replace all editable fields.

### Request
```http
PUT /api/products/{id}/
```

### Request Body
```json
{
  "name": "Gaming Mouse",
  "price": "49.99",
  "stock": 50,
  "category_id": 1,
  "is_active": true
}
```

### Sample Response
```json
{
  "success": true,
  "message": "Product updated successfully.",
  "data": {
    "id": 1,
    "name": "Gaming Mouse",
    "price": "49.99",
    "stock": 50
  },
  "errors": null
}
```

---

## 5. Partial Update
Update only selected fields.

### Request
```http
PATCH /api/products/{id}/
```

### Request Body
```json
{
  "stock": 25
}
```

### Sample Response
```json
{
  "success": true,
  "message": "Product updated successfully.",
  "data": {
    "id": 1,
    "stock": 25
  },
  "errors": null
}
```

---

## 6. Delete Product
Delete a product by ID.

### Request
```http
DELETE /api/products/{id}/
```

### Sample Response
```json
{
  "success": true,
  "message": "Product deleted successfully.",
  "data": null,
  "errors": null
}
```

---

# Common Errors

## Not Found
```json
{
  "success": false,
  "message": "Product not found.",
  "data": null,
  "errors": {
    "product": ["No product exists with the given ID."]
  }
}
```

## Invalid Category
```json
{
  "success": false,
  "message": "Validation failed.",
  "data": null,
  "errors": {
    "category_id": ["Invalid pk \"1\" - object does not exist."]
  }
}
```

---

# Developer Notes
- Use decimal strings for `price`.
- `category_id` must reference an existing category.
- `PUT` replaces fields; `PATCH` updates partial fields.
- Add pagination, filtering, authentication, and permissions for production use.

