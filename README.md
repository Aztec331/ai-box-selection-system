# AI Box Selection System

A Django REST Framework backend that automatically recommends the most suitable shipping box for an order based on product dimensions, total weight, total volume, and box cost.

The system provides REST APIs for managing products, shipping boxes, and orders. A recommendation service evaluates available boxes and selects the lowest-cost box that satisfies the order's constraints.

---

## Table of Contents

- [1. Problem Statement](#1-problem-statement)
- [2. Objectives](#2-objectives)
- [3. Features](#3-features)
- [4. System Design](#4-system-design)
- [5. Application Architecture](#5-application-architecture)
- [6. Database Design](#6-database-design)
- [7. Data Models](#7-data-models)
- [8. Box Recommendation Logic](#8-box-recommendation-logic)
- [9. API Design](#9-api-design)
- [10. API Examples](#10-api-examples)
- [11. Validation and Error Handling](#11-validation-and-error-handling)
- [12. Project Structure](#12-project-structure)
- [13. Technology Stack](#13-technology-stack)
- [14. Environment Configuration](#14-environment-configuration)
- [15. Installation and Setup](#15-installation-and-setup)
- [16. Database Setup and Migrations](#16-database-setup-and-migrations)
- [17. Running the Application](#17-running-the-application)
- [18. Testing](#18-testing)
- [19. Test Scenarios](#19-test-scenarios)
- [20. Design Decisions](#20-design-decisions)
- [21. Assumptions and Limitations](#21-assumptions-and-limitations)
- [22. Future Improvements](#22-future-improvements)
- [23. AI Usage](#23-ai-usage)
- [24. Author](#24-author)

---

# 1. Problem Statement

When an order contains one or more products, selecting an appropriate shipping box manually can be inefficient.

The system should determine which available box can accommodate the order while considering:

- Product dimensions
- Product weight
- Product quantity
- Total order volume
- Box dimensions
- Maximum box weight
- Box cost

The goal is to recommend the **lowest-cost box that satisfies the required constraints**.

---

# 2. Objectives

The main objectives of this project are:

1. Provide REST APIs for managing products and boxes.
2. Allow creation of orders containing multiple products.
3. Validate product IDs and quantities.
4. Calculate order weight and volume.
5. Check whether products fit inside available boxes.
6. Consider different orientations of product dimensions.
7. Select the lowest-cost suitable box.
8. Store the recommended box against the order.
9. Handle cases where no suitable box exists.
10. Provide automated tests for the core functionality.

---

# 3. Features

### Product Management

- Create products
- List products
- Store product dimensions and weight

### Box Management

- Create shipping boxes
- List available boxes
- Store dimensions, maximum weight, and cost

### Order Management

- Create orders
- Add multiple products to an order
- Specify product quantities
- List orders with their items

### Box Recommendation

- Calculate total order weight
- Calculate total order volume
- Check box weight capacity
- Check box volume capacity
- Check product dimensions against box dimensions
- Consider product rotations
- Select the lowest-cost suitable box
- Save the recommendation to the order

### Validation

- Reject non-existent products
- Reject zero or negative quantities
- Return `404` for non-existent orders
- Return `400` when no suitable box exists

---

# 4. System Design

The application follows a simple layered architecture.

```text
                    Client
                      |
                      | HTTP / JSON
                      v
              Django REST Framework
                      |
                      v
                 API Views
                      |
          +-----------+-----------+
          |                       |
          v                       v
     Serializers             Services
          |                       |
          |                       |
          +-----------+-----------+
                      |
                      v
                  Django ORM
                      |
                      v
                 PostgreSQL
```

### Request Flow

For a recommendation request:

```text
Client
  |
  | POST /api/orders/{id}/recommend-box/
  v
Django URL Router
  |
  v
Recommendation View
  |
  v
Recommendation Service
  |
  +--> Load Order + Products
  |
  +--> Calculate total weight
  |
  +--> Calculate total volume
  |
  +--> Check product dimensions
  |
  +--> Evaluate available boxes
  |
  +--> Select lowest-cost suitable box
  |
  v
Update Order.box
  |
  v
JSON Response
```

---

# 5. Application Architecture

The project separates responsibilities into different layers.

### Models

`models.py`

Responsible for:

- Database structure
- Relationships
- Field definitions

### Serializers

`serializers.py`

Responsible for:

- Converting Django model data to JSON
- Converting incoming JSON to validated Python data
- Request validation

### Views

`views.py`

Responsible for:

- Handling HTTP requests
- Calling serializers
- Calling business logic
- Returning HTTP responses

### Recommendation Service

`services/recommendation.py`

Responsible for:

- Box selection logic
- Dimension checking
- Weight calculations
- Volume calculations
- Cost-based selection

### URLs

`urls.py`

Responsible for mapping HTTP endpoints to views.

---

# 6. Database Design

PostgreSQL is used as the relational database.

## Entity Relationship

```text
Product
   |
   | 1
   |
   | N
OrderItem
   |
   | N
   |
   | 1
Order
   |
   | N
   |
   | 1
Box
```

More specifically:

```text
Product 1 -------- N OrderItem N -------- 1 Order
                                           |
                                           |
                                           N
                                           |
                                           1
                                          Box
```

### Relationships

#### Product → OrderItem

One product can appear in many order items.

```text
Product 1 ---- N OrderItem
```

#### Order → OrderItem

One order can contain multiple order items.

```text
Order 1 ---- N OrderItem
```

#### Box → Order

A box can be assigned to multiple orders over time.

An order can have zero or one recommended box.

```text
Box 1 ---- N Order
```

---

# 7. Data Models

## Product

| Field  | Type    | Description    |
| ------ | ------- | -------------- |
| id     | Integer | Primary key    |
| name   | String  | Product name   |
| length | Decimal | Product length |
| width  | Decimal | Product width  |
| height | Decimal | Product height |
| weight | Decimal | Product weight |

---

## Box

| Field      | Type    | Description              |
| ---------- | ------- | ------------------------ |
| id         | Integer | Primary key              |
| name       | String  | Box name                 |
| length     | Decimal | Box length               |
| width      | Decimal | Box width                |
| height     | Decimal | Box height               |
| max_weight | Decimal | Maximum supported weight |
| cost       | Decimal | Box cost                 |

---

## Order

| Field      | Type        | Description          |
| ---------- | ----------- | --------------------- |
| id         | Integer     | Primary key            |
| box        | Foreign Key | Recommended box        |
| created_at | DateTime    | Order creation time    |

The `box` field can be null because an order may not have a suitable box.

---

## OrderItem

| Field    | Type        | Description       |
| -------- | ----------- | ------------------ |
| id       | Integer     | Primary key         |
| order    | Foreign Key | Parent order        |
| product  | Foreign Key | Ordered product      |
| quantity | Integer     | Quantity ordered    |

---

# 8. Box Recommendation Logic

The recommendation logic is implemented in:

```text
api/services/recommendation.py
```

## Step 1 — Calculate Total Weight

For every order item:

```text
product weight × quantity
```

The values are summed to calculate total order weight.

The box must satisfy:

```text
total weight <= box maximum weight
```

---

## Step 2 — Calculate Total Volume

For each product:

```text
length × width × height
```

Then:

```text
product volume × quantity
```

is added to the total order volume.

The box must have sufficient volume:

```text
total order volume <= box volume
```

---

## Step 3 — Check Product Dimensions

Product dimensions are checked against the box dimensions.

The implementation uses permutations of:

```text
length
width
height
```

to support different orientations.

For example:

```text
Product:
60 × 40 × 10

Box:
50 × 40 × 25
```

The product cannot fit because the `60` dimension cannot fit inside the box's largest dimension of `50`.

---

## Step 4 — Filter Suitable Boxes

A box is rejected if:

- Maximum weight is insufficient
- Volume is insufficient
- Any product cannot fit dimensionally

Only boxes satisfying all constraints remain.

---

## Step 5 — Select Lowest-Cost Box

The suitable boxes are sorted by cost.

The first box is returned.

Therefore, the system selects:

```text
lowest-cost suitable box
```

rather than simply selecting the smallest box.

---

# 9. API Design

All application endpoints use the `/api/` prefix.

Base URL:

```text
http://127.0.0.1:8000/api/
```

## Product APIs

| Method | Endpoint         | Description    |
| ------ | ---------------- | -------------- |
| POST   | `/api/products/` | Create product |
| GET    | `/api/products/` | List products  |

---

## Box APIs

| Method | Endpoint      | Description |
| ------ | ------------- | ----------- |
| POST   | `/api/boxes/` | Create box  |
| GET    | `/api/boxes/` | List boxes  |

---

## Order APIs

| Method | Endpoint       | Description  |
| ------ | -------------- | ------------ |
| POST   | `/api/orders/` | Create order |
| GET    | `/api/orders/` | List orders  |

---

## Recommendation API

| Method | Endpoint                                | Description               |
| ------ | ---------------------------------------- | -------------------------- |
| POST   | `/api/orders/{order_id}/recommend-box/`  | Recommend and save a box   |

---

# 10. API Examples

## Create Product

```http
POST /api/products/
Content-Type: application/json
```

Request:

```json
{
    "name": "Laptop",
    "length": 35.50,
    "width": 24.00,
    "height": 2.00,
    "weight": 1.80
}
```

---

## Create Box

```http
POST /api/boxes/
Content-Type: application/json
```

Request:

```json
{
    "name": "Medium Box",
    "length": 50.00,
    "width": 40.00,
    "height": 25.00,
    "max_weight": 10.00,
    "cost": 60.00
}
```

---

## Create Order

```http
POST /api/orders/
Content-Type: application/json
```

Request:

```json
{
    "items": [
        {
            "product_id": 1,
            "quantity": 2
        },
        {
            "product_id": 3,
            "quantity": 1
        }
    ]
}
```

Response:

```json
{
    "id": 1,
    "box": null,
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
}
```

---

## Recommend Box

```http
POST /api/orders/1/recommend-box/
```

Response:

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

# 11. Validation and Error Handling

### Invalid Product

If an order references a product that does not exist:

```json
{
    "product_id": 999,
    "quantity": 1
}
```

the API returns:

```text
400 Bad Request
```

---

### Invalid Quantity

Quantity must be greater than zero.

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

---

### Order Not Found

```http
POST /api/orders/999/recommend-box/
```

returns:

```text
404 Not Found
```

```json
{
    "error": "Order not found."
}
```

---

### No Suitable Box

If no available box satisfies the order:

```text
400 Bad Request
```

```json
{
    "error": "No suitable box found for this order."
}
```

---

# 12. Project Structure

```text
ai-box-selection-system/
│
├── api/
│   ├── migrations/
│   │   └── 0001_initial.py
│   │
│   ├── services/
│   │   └── recommendation.py
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
├── README.md
├── TEST_OUTPUT.md
├── AI_USAGE.md
├── requirements.txt
├── .env
└── .gitignore
```

---

# 13. Technology Stack

### Backend

- Python
- Django
- Django REST Framework

### Database

- PostgreSQL

### Supporting Tools

- python-dotenv
- Postman
- Git
- GitHub

---

# 14. Environment Configuration

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key

DB_NAME=ai_box_selection_system
DB_USER=postgres
DB_PASSWORD=your-postgres-password
DB_HOST=localhost
DB_PORT=5432
```

Environment variables are loaded using `python-dotenv`.

The `.env` file should not be committed to source control.

---

# 15. Installation and Setup

## Clone the repository

```bash
git clone https://github.com/Aztec331/ai-box-selection-system.git
cd ai-box-selection-system
```

## Create virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
```

Activate:

```powershell
.venv\Scripts\Activate.ps1
```

## Install dependencies

```powershell
pip install -r requirements.txt
```

---

# 16. Database Setup and Migrations

Create a PostgreSQL database named:

```text
ai_box_selection_system
```

Configure the database credentials in `.env`.

Run:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Verify the project:

```powershell
python manage.py check
```

Expected:

```text
System check identified no issues.
```

---

# 17. Running the Application

Start the development server:

```powershell
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

The API is available under:

```text
http://127.0.0.1:8000/api/
```

---

# 18. Testing

Run the automated test suite:

```powershell
python manage.py test
```

Current result:

```text
Found 10 test(s).
..........
----------------------------------------------------------------------
Ran 10 tests in 0.171s

OK
```

The tests cover:

- Product creation
- Product listing
- Box creation
- Box listing
- Order creation
- Invalid product validation
- Invalid quantity validation
- Successful box recommendation
- No suitable box
- Non-existent order

Manual API testing was performed using Postman.

Detailed API requests, responses, error cases, recommendation scenarios, and test output are available in:

```text
TEST_OUTPUT.md
```

---

# 19. Test Scenarios

The recommendation logic was manually verified against multiple scenarios.

| Scenario                  | Expected Result |
| -------------------------- | ---------------- |
| Laptop × 2 + Keyboard × 1  | Medium Box       |
| Monitor × 2                | Large Box        |
| Monitor × 10                | No suitable box  |
| Headphones × 1              | Small Box        |

These scenarios verify:

- Normal box selection
- Dimension constraints
- Weight constraints
- No-suitable-box handling
- Cheapest suitable box selection

---

# 20. Design Decisions

### Function-Based API Views

Function-based DRF views were used because the project has a small number of endpoints and the approach keeps the implementation simple and easy to understand.

### Service Layer

Recommendation logic is kept separate from `views.py` in:

```text
api/services/recommendation.py
```

This prevents business logic from being tightly coupled to HTTP request handling.

### Serializers

DRF ModelSerializers are used for request validation and JSON serialization.

For order items, the API accepts:

```json
{
    "product_id": 1,
    "quantity": 2
}
```

and returns:

```json
{
    "product_id": 1,
    "product_name": "Laptop",
    "quantity": 2
}
```

This provides useful product information to API consumers while keeping the request payload simple.

### Database Transactions

Order creation uses:

```python
transaction.atomic()
```

so that creation of an order and its order items is treated as a single database transaction.

---

# 21. Assumptions and Limitations

This project is intentionally implemented as a simplified prototype suitable for the assignment.

### Assumptions

- Product dimensions are provided using consistent units.
- Product weight is provided using consistent units.
- Box cost is used to select the cheapest suitable box.
- Products can be rotated to different orientations.
- The recommendation checks each product against the selected box dimensions.

### Limitations

The current implementation does not perform advanced 3D bin-packing.

For example, it does not calculate the exact physical arrangement of multiple different products inside a box.

Instead, it uses:

- Total volume
- Total weight
- Individual product dimension checks

as simplified packing constraints.

Authentication and authorization are not implemented because they were not required for the assignment.

The project currently provides a backend REST API and does not include a frontend application.

---

# 22. Future Improvements

If this system were developed beyond the assignment prototype, possible improvements would include:

- Authentication and authorization
- Product and box update/delete endpoints
- Pagination
- Filtering and searching
- More detailed API documentation using OpenAPI/Swagger
- Advanced 3D bin-packing algorithms
- Support for multiple boxes per order
- Optimization for shipping cost and space utilization
- Docker-based deployment
- Production database configuration
- Automated CI/CD testing
- Frontend dashboard for managing products, orders, and recommendations

---

# 23. AI Usage

AI tools were used during development for:

- Understanding Django and Django REST Framework concepts
- Generating initial implementation suggestions
- Debugging errors
- Reviewing API design
- Improving code readability
- Creating documentation

AI-generated suggestions were manually reviewed, tested, and corrected during implementation.

Known AI mistakes and the corrections made during development are documented in:

```text
AI_USAGE.md
```

---

# 24. Author

**Aditya Babar**

Django REST Framework Internship Assignment

GitHub: [https://github.com/Aztec331/ai-box-selection-system](https://github.com/Aztec331/ai-box-selection-system)
