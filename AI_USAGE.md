# AI Usage

## Overview

AI assistance was used during the development of the AI Box Selection System as a development aid.

The AI was used for:

- Understanding Django and Django REST Framework concepts
- Planning the backend implementation
- Suggesting code structure and implementation approaches
- Debugging development issues
- Reviewing serializers, views, URLs, and business logic
- Designing and reviewing the box recommendation logic
- Suggesting test scenarios
- Reviewing API responses
- Preparing project documentation

All AI-generated suggestions were reviewed, tested, and adapted before being included in the project.

---

## Areas Where AI Assistance Was Used

### 1. Project Planning

AI assistance was used to break the assignment into smaller implementation slices.

The project was developed incrementally, covering:

- Database models
- Product APIs
- Box APIs
- Order APIs
- Serializers
- Recommendation service
- Recommendation API
- Automated tests
- API testing documentation
- Project documentation

This helped keep the implementation manageable and allowed each part to be tested before moving to the next part.

---

### 2. Django REST Framework Implementation

AI assistance was used while implementing:

- Function-based DRF views
- `ModelSerializer` classes
- URL routing
- Request validation
- HTTP response handling
- Database transactions

The implementation was kept intentionally simple because this project was developed as an internship assignment rather than a production system.

---

### 3. Recommendation Logic

AI assistance was used to design and review the box recommendation algorithm.

The final implementation considers:

- Total order weight
- Total order volume
- Box maximum weight
- Box volume
- Product dimensions
- Different product orientations
- Box cost

The final algorithm selects the lowest-cost box that satisfies the implemented constraints.

The recommendation logic was manually tested against multiple scenarios, including:

- Small box recommendation
- Medium box recommendation
- Large box recommendation
- Orders exceeding available box capacity
- Non-existent orders

---

# AI Mistakes and Corrections

AI assistance was not treated as automatically correct. During development, several issues were identified and corrected through manual review and testing.

## 1. Order Item Response Did Not Include Product Information

### Issue

The initial order response only returned the quantity for each order item.

For example:

```json
{
    "items": [
        {
            "quantity": 2
        }
    ]
}
```

This was not sufficient for an API consumer because it did not identify which product the quantity belonged to.

### Correction

The `OrderItemSerializer` was updated so that the response includes:

- `product_id`
- `product_name`
- `quantity`

The final response is:

```json
{
    "items": [
        {
            "product_id": 1,
            "product_name": "Laptop",
            "quantity": 2
        }
    ]
}
```

This provides the frontend/API consumer with the necessary product information.

---

## 2. Slice 5 Was Not Properly Closed Before Moving Forward

### Issue

During the slice-based development workflow, AI assistance failed to remind the developer to stage, commit, and push the completed Slice 5 changes before moving to the next slice.

The developer identified the omission.

### Correction

The changes were committed and pushed before continuing with the next development slice.

This reinforced the workflow of completing, testing, committing, and pushing each project slice before starting the next one.

---

## 3. `TEST_OUTPUT.md` Content Was Initially Not Provided

### Issue

AI assistance instructed the developer to create `TEST_OUTPUT.md` but initially failed to provide the actual file content.

The developer identified this omission.

### Correction

A complete `TEST_OUTPUT.md` was subsequently created containing:

- Product API examples
- Box API examples
- Order API examples
- Box recommendation examples
- Successful recommendation scenarios
- No-suitable-box response
- Order-not-found response
- Validation examples
- Automated test output

The final automated test result documented in the file was:

```text
Found 10 test(s).
..........
----------------------------------------------------------------------
Ran 10 tests in 0.171s

OK
```

---

## 4. README Markdown Formatting Problems

### Issue

During the documentation process, AI-generated README content repeatedly contained incorrectly escaped Markdown characters and encoding issues.

Examples included:

```text
\#
\##
\`\`\`
\|
```

and incorrectly encoded characters such as:

```text
→
×
│
```

If committed as-is, these would have resulted in poor GitHub Markdown rendering.

### Correction

The developer identified the formatting issue and corrected the README so that:

- Markdown headings use normal `#`, `##`, and `###`
- Code blocks use normal triple backticks
- Tables use normal Markdown syntax
- Inline code uses normal backticks
- Links use valid Markdown
- Special characters use correct encoding

The README was reviewed before being pushed.

---

## 5. Fresh Django Shell Session Import Error

### Issue

While testing the recommendation service in a new Django shell session, the following error occurred:

```text
NameError: name 'recommend_box' is not defined
```

The recommendation function had not been imported into that shell session.

### Correction

The required imports were added:

```python
from api.models import Order
from api.services.recommendation import recommend_box
```

The recommendation was then executed successfully.

This was a shell-session usage issue rather than a defect in the recommendation implementation.

---

# Verification Process

AI-generated suggestions were not considered complete until they were manually verified.

The following verification methods were used:

### Django System Check

```powershell
python manage.py check
```

Result:

```text
System check identified no issues.
```

### Automated Tests

```powershell
python manage.py test
```

Final result:

```text
Found 10 test(s).
..........
----------------------------------------------------------------------
Ran 10 tests in 0.171s

OK
```

### Manual API Testing

The REST APIs were tested using Postman, including:

- Product creation
- Product listing
- Box creation
- Box listing
- Order creation
- Order listing
- Box recommendation
- Invalid order handling
- No suitable box handling
- Invalid product validation
- Invalid quantity validation

### Recommendation Testing

Multiple orders were tested to verify different recommendation outcomes:

| Scenario | Result |
|---|---|
| Laptop × 2 + Keyboard × 1 | Medium Box |
| Monitor × 2 | Large Box |
| Monitor × 10 | No suitable box |
| Headphones × 1 | Small Box |

---

# Human Review

AI assistance was used as a development aid rather than as an authoritative source.

The developer was responsible for:

- Reviewing generated code
- Understanding the implementation
- Running the application
- Testing API behavior
- Identifying incorrect responses
- Correcting implementation issues
- Verifying database behavior
- Running automated tests
- Reviewing documentation
- Making final implementation decisions

The final implementation was therefore based on a combination of AI assistance and manual development, testing, and review.

---

# Conclusion

AI assistance helped accelerate development, debugging, planning, and documentation of the project.

However, the development process demonstrated that AI-generated suggestions require verification. Several issues were identified during implementation, including API response design, development workflow omissions, documentation generation problems, and a shell-session import error.

Each identified issue was reviewed and corrected before the corresponding project work was considered complete.
