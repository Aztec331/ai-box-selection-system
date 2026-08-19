# API Test Output

This document contains example API requests, responses, validation results, and automated test results for the AI Box Selection System.

## 1. Product API

### Get Products

**Request**

```http
GET http://127.0.0.1:8000/api/products/
```

**Response**

```json
[
    {
        "id": 1,
        "name": "Laptop",
        "length": "35.50",
        "width": "24.00",
        "height": "2.00",
        "weight": "1.80"
    },
    {
        "id": 2,
        "name": "Monitor",
        "length": "60.00",
        "width": "40.00",
        "height": "10.00",
        "weight": "4.50"
    },
    {
        "id": 3,
        "name": "Keyboard",
        "length": "45.00",
        "width": "15.00",
        "height": "5.00",
        "weight": "1.20"
    },
    {
        "id": 4,
        "name": "Headphones",
        "length": "25.00",
        "width": "20.00",
        "height": "12.00",
        "weight": "0.80"
    }
]
```

---

## 2. Box API

### Get Boxes

**Request**

```http
GET http://127.0.0.1:8000/api/boxes/
```

**Response**

```json
[
    {
        "id": 1,
        "name": "Small Box",
        "length": "30.00",
        "width": "25.00",
        "height": "15.00",
        "max_weight": "5.00",
        "cost": "40.00"
    },
    {
        "id": 2,
        "name": "Medium Box",
        "length": "50.00",
        "width": "40.00",
        "height": "25.00",
        "max_weight": "10.00",
        "cost": "60.00"
    },
    {
        "id": 3,
        "name": "Large Box",
        "length": "70.00",
        "width": "50.00",
        "height": "40.00",
        "max_weight": "20.00",
        "cost": "90.00"
    },
    {
        "id": 4,
        "name": "Extra Large Box",
        "length": "100.00",
        "width": "80.00",
        "height": "60.00",
        "max_weight": "30.00",
        "cost": "130.00"
    }
]
```

---

## 3. Order API

### Get Orders

**Request**

```http
GET http://127.0.0.1:8000/api/orders/
```

**Response**

```json
[
    {
        "id": 3,
        "box": null,
        "created_at": "2026-08-19T11:36:53.051083Z",
        "items": [
            {
                "product_id": 2,
                "product_name": "Monitor",
                "quantity": 10
            }
        ]
    },
    {
        "id": 1,
        "box": 2,
        "created_at": "2026-08-19T10:13:30.832176Z",
        "items": [
            {
                "product_id": 1,
                "product_name": "Laptop",
                "quantity": 2
            },
            {
                "product_id": 3,
                "product_name": "Keyboard",
                "quantity": 1
            }
        ]
    },
    {
        "id": 2,
        "box": 3,
        "created_at": "2026-08-19T11:13:53.411651Z",
        "items": [
            {
                "product_id": 2,
                "product_name": "Monitor",
                "quantity": 2
            }
        ]
    },
    {
        "id": 4,
        "box": 1,
        "created_at": "2026-08-19T11:43:33.320473Z",
        "items": [
            {
                "product_id": 4,
                "product_name": "Headphones",
                "quantity": 1
            }
        ]
    }
]
```

---

## 4. Box Recommendation API

### Successful Recommendation

**Request**

```http
POST http://127.0.0.1:8000/api/orders/1/recommend-box/
```

**Response — 200 OK**

```json
{
    "order_id": 1,
    "recommended_box": {
        "id": 2,
        "name": "Medium Box",
        "length": 50.0,
        "width": 40.0,
        "height": 25.0,
        "max_weight": 10.0,
        "cost": 60.0
    }
}
```

---

## 5. Recommendation Scenarios

| Order | Products | Result |
|---|---|---|
| 1 | Laptop × 2, Keyboard × 1 | Medium Box |
| 2 | Monitor × 2 | Large Box |
| 3 | Monitor × 10 | No suitable box |
| 4 | Headphones × 1 | Small Box |

### No Suitable Box

**Request**

```http
POST http://127.0.0.1:8000/api/orders/3/recommend-box/
```

**Response — 400 Bad Request**

```json
{
    "error": "No suitable box found for this order."
}
```

### Order Not Found

**Request**

```http
POST http://127.0.0.1:8000/api/orders/999/recommend-box/
```

**Response — 404 Not Found**

```json
{
    "error": "Order not found."
}
```

---

## 6. Validation Tests

### Invalid Quantity

Sending an order item with:

```json
{
    "product_id": 1,
    "quantity": 0
}
```

returns:

```text
400 Bad Request
```

because quantity must be greater than zero.

### Invalid Product

Sending an order item with:

```json
{
    "product_id": 999,
    "quantity": 1
}
```

returns:

```text
400 Bad Request
```

because the product does not exist.

---

## 7. Automated Tests

Command:

```powershell
python manage.py test
```

Result:

```text
Found 10 test(s).
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
..........
----------------------------------------------------------------------
Ran 10 tests in 0.171s

OK
Destroying test database for alias 'default'...
```

### Test Result

**10/10 tests passed.**
