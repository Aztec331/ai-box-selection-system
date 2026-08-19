from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Product, Box
from .serializers import ProductSerializer, BoxSerializer


@api_view(["GET", "POST"])
def products(request):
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
def boxes(request):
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