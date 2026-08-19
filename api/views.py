from django.db import transaction

from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

from .models import Product, Box, Order
from .serializers import ProductSerializer, BoxSerializer, OrderSerializer
from .services.recommendation import recommend_box

@api_view(["GET", "POST"])
def products(request: Request) -> Response:
    if request.method == "POST":
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            product = serializer.save()

            return Response(
                ProductSerializer(product).data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )

    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK,
    )

@api_view(["GET", "POST"])
def boxes(request: Request) -> Response:
    if request.method == "POST":
        serializer = BoxSerializer(data=request.data)

        if serializer.is_valid():
            box = serializer.save()

            return Response(
                BoxSerializer(box).data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )

    boxes = Box.objects.all()
    serializer = BoxSerializer(boxes, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK,
    )


@api_view(["GET", "POST"])
def orders(request: Request) -> Response:
    if request.method == "POST":
        serializer = OrderSerializer(data=request.data)

        if serializer.is_valid():
            with transaction.atomic():
                order = serializer.save()

            return Response(
                OrderSerializer(order).data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )

    orders = Order.objects.prefetch_related("items").all()
    serializer = OrderSerializer(orders, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
def recommend_order_box(request: Request, order_id: int) -> Response:
    try:
        order = Order.objects.get(id=order_id)
    except Order.DoesNotExist:
        return Response(
            {"error": "Order not found."},
            status=status.HTTP_404_NOT_FOUND,
        )

    box = recommend_box(order)

    if box is None:
        return Response(
            {"error": "No suitable box found for this order."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    order.box = box
    order.save(update_fields=["box"])

    return Response(
        {
            "order_id": order.id,
            "recommended_box": {
                "id": box.id,
                "name": box.name,
                "length": box.length,
                "width": box.width,
                "height": box.height,
                "max_weight": box.max_weight,
                "cost": box.cost,
            },
        },
        status=status.HTTP_200_OK,
    )
