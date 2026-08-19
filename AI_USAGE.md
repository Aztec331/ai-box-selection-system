# AI Usage

## Overview

AI assistance was used during the development of the AI Box Selection System as a development aid.

AI-generated suggestions were reviewed, tested, and adapted before being included in the project. The developer remained responsible for understanding, validating, and making the final implementation decisions.

---

## AI Tools Used

### ChatGPT

ChatGPT was used throughout development for:

- Understanding Django and Django REST Framework concepts
- Planning the backend implementation
- Suggesting code structure and implementation approaches
- Debugging development issues
- Reviewing serializers, views, URLs, and business logic
- Designing and reviewing the box recommendation logic
- Suggesting test scenarios
- Reviewing API responses
- Preparing project documentation

No AI-generated code or documentation was accepted without review and verification.

---

## Representative Prompts Used

The following are representative examples of prompts used during development.

### Backend Implementation

> "Let's begin Slice 4."

> "This is our current serializers.py, what next?"

These prompts were used to continue the implementation incrementally and determine the next backend component to implement.

### Recommendation Logic

> "I guess this version is better..."

The recommendation implementation was reviewed and refined to handle product dimensions, box dimensions, weight, volume, and cost.

### API Response Review

> "Our response is correct? As it only shows quantity but doesn't show quantity of which product."

This identified an API response design issue and resulted in the OrderItem response being updated to include `product_id`, `product_name`, and `quantity`.

### Testing

> "We should test 1 or 2 more for all scenarios."

This was used to verify multiple recommendation outcomes, including successful recommendations and cases where no suitable box existed.

### Documentation

> "Make a professional README."

AI assistance was used to draft project documentation, which was subsequently reviewed and corrected manually.

---

## Accepted Outputs

AI-generated suggestions were accepted when they matched the project requirements and passed manual verification.

### Recommendation Service

The recommendation service structure was accepted after verifying that it:

- Calculates total order weight
- Calculates total order volume
- Checks box capacity
- Checks product dimensions
- Supports different product orientations
- Selects the lowest-cost suitable box

### Serializer Structure

The final serializer design was accepted after verifying the API response and correcting the OrderItem representation to expose:

- `product_id`
- `product_name`
- `quantity`

### API Structure

The function-based DRF view approach was accepted because it was appropriate for the small scope of the internship assignment and remained simple to understand and test.

---

## Rejected or Corrected Outputs

AI-generated outputs were rejected or corrected when they did not satisfy the project requirements.

### Order Item Response

The initial implementation exposed only:

```json
{
    "quantity": 2
}
```

This was rejected because the API consumer could not determine which product the quantity belonged to.

It was corrected to:

```json
{
    "product_id": 1,
    "product_name": "Laptop",
    "quantity": 2
}
```

### README Markdown Formatting

Several generated README versions contained incorrectly escaped Markdown characters and encoding issues.

Examples included:

```text
\#
\##
\`\`\`
\|
```

and incorrectly encoded characters.

These versions were rejected because they would not render correctly on GitHub.

The Markdown was corrected and manually reviewed before the README was pushed.

### Missing TEST_OUTPUT.md Content

AI assistance initially instructed the developer to create `TEST_OUTPUT.md` without providing the actual file content.

This was identified as an omission.

A complete `TEST_OUTPUT.md` was subsequently created containing API examples, responses, validation cases, recommendation scenarios, and the automated test output.

---

# AI Mistakes and Corrections

AI assistance was not treated as automatically correct. During development, several issues were identified and corrected through manual review and testing.

## 1. Order Item Response Did Not Include Product Information

### Issue

The initial order response only returned the quantity for each order item.

### Correction

The `OrderItemSerializer` was updated to return:

- `product_id`
- `product_name`
- `quantity`

---

## 2. Slice 5 Was Not Properly Closed Before Moving Forward

### Issue

AI assistance failed to remind the developer to stage, commit, and push the completed Slice 5 changes before moving to the next slice.

### Correction

The changes were committed and pushed before continuing.

This reinforced the workflow of completing, testing, committing, and pushing each project slice before starting the next one.

---

## 3. TEST_OUTPUT.md Content Was Initially Not Provided

### Issue

AI assistance instructed the developer to create `TEST_OUTPUT.md` but initially failed to provide the actual file content.

### Correction

The complete test-output document was subsequently created and committed.

---

## 4. README Markdown Formatting Problems

### Issue

AI-generated README content repeatedly contained incorrectly escaped Markdown and encoding issues.

### Correction

The README was manually corrected so that it uses valid GitHub Markdown and correct character encoding before being pushed.

---

## 5. Fresh Django Shell Session Import Error

### Issue

A fresh Django shell session produced:

```text
NameError: name 'recommend_box' is not defined
```

because the recommendation function had not been imported into that shell session.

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

The following verification methods were used.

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
Ran 10 tests in 0.182s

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

Multiple scenarios were verified:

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

The final implementation was based on a combination of AI assistance and manual development, testing, and review.

---

# Conclusion

AI assistance helped accelerate development, debugging, planning, and documentation of the project.

However, the development process demonstrated that AI-generated suggestions require verification. Issues involving API response design, development workflow, documentation formatting, and development-environment usage were identified and corrected before completion.

The final implementation was manually reviewed and verified using Django checks, automated tests, and Postman API testing.
