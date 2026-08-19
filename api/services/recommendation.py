from decimal import Decimal
from itertools import permutations

from ..models import Box, Order, Product


def product_fits_box(product: Product, box: Box) -> bool:
    product_dimensions = [
        product.length,
        product.width,
        product.height,
    ]

    box_dimensions = [
        box.length,
        box.width,
        box.height,
    ]

    for dimensions in permutations(product_dimensions):
        if (
            dimensions[0] <= box_dimensions[0]
            and dimensions[1] <= box_dimensions[1]
            and dimensions[2] <= box_dimensions[2]
        ):
            return True

    return False


def recommend_box(order: Order) -> Box | None:
    total_weight = Decimal("0")
    total_volume = Decimal("0")

    order_items = list(
        order.items.select_related("product").all()
    )

    if not order_items:
        return None

    for item in order_items:
        product = item.product

        product_volume = (
            product.length
            * product.width
            * product.height
        )

        total_weight += product.weight * item.quantity
        total_volume += product_volume * item.quantity

    suitable_boxes = []

    for box in Box.objects.all():
        box_volume = (
            box.length
            * box.width
            * box.height
        )

        if box.max_weight < total_weight:
            continue

        if box_volume < total_volume:
            continue

        all_products_fit = True

        for item in order_items:
            if not product_fits_box(item.product, box):
                all_products_fit = False
                break

        if all_products_fit:
            suitable_boxes.append(box)

    if not suitable_boxes:
        return None

    suitable_boxes.sort(key=lambda box: box.cost)

    return suitable_boxes[0]