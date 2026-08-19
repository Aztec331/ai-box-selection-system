from rest_framework import status
from rest_framework.test import APITestCase

from .models import Box, Order, OrderItem, Product


class ProductAPITests(APITestCase):

    def test_create_product(self):
        data = {
            "name": "Laptop",
            "length": 35.50,
            "width": 24.00,
            "height": 2.00,
            "weight": 1.80,
        }

        response = self.client.post(
            "/api/products/",
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )
        self.assertEqual(response.data["name"], "Laptop")

    def test_list_products(self):
        Product.objects.create(
            name="Laptop",
            length=35.50,
            width=24.00,
            height=2.00,
            weight=1.80,
        )

        response = self.client.get("/api/products/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertEqual(len(response.data), 1)


class BoxAPITests(APITestCase):

    def test_create_box(self):
        data = {
            "name": "Small Box",
            "length": 30.00,
            "width": 25.00,
            "height": 15.00,
            "max_weight": 5.00,
            "cost": 40.00,
        }

        response = self.client.post(
            "/api/boxes/",
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )
        self.assertEqual(response.data["name"], "Small Box")

    def test_list_boxes(self):
        Box.objects.create(
            name="Small Box",
            length=30.00,
            width=25.00,
            height=15.00,
            max_weight=5.00,
            cost=40.00,
        )

        response = self.client.get("/api/boxes/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertEqual(len(response.data), 1)


class OrderAPITests(APITestCase):

    def setUp(self):
        self.product = Product.objects.create(
            name="Laptop",
            length=35.50,
            width=24.00,
            height=2.00,
            weight=1.80,
        )

        self.box = Box.objects.create(
            name="Medium Box",
            length=50.00,
            width=40.00,
            height=25.00,
            max_weight=10.00,
            cost=60.00,
        )

    def test_create_order(self):
        data = {
            "items": [
                {
                    "product_id": self.product.id,
                    "quantity": 2,
                }
            ]
        }

        response = self.client.post(
            "/api/orders/",
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )
        self.assertEqual(
            response.data["items"][0]["product_id"],
            self.product.id,
        )
        self.assertEqual(
            response.data["items"][0]["product_name"],
            "Laptop",
        )
        self.assertEqual(
            response.data["items"][0]["quantity"],
            2,
        )

        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(OrderItem.objects.count(), 1)

    def test_invalid_quantity(self):
        data = {
            "items": [
                {
                    "product_id": self.product.id,
                    "quantity": 0,
                }
            ]
        }

        response = self.client.post(
            "/api/orders/",
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_invalid_product(self):
        data = {
            "items": [
                {
                    "product_id": 999,
                    "quantity": 1,
                }
            ]
        }

        response = self.client.post(
            "/api/orders/",
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )


class RecommendationAPITests(APITestCase):

    def setUp(self):
        self.product = Product.objects.create(
            name="Headphones",
            length=25.00,
            width=20.00,
            height=12.00,
            weight=0.80,
        )

        self.small_box = Box.objects.create(
            name="Small Box",
            length=30.00,
            width=25.00,
            height=15.00,
            max_weight=5.00,
            cost=40.00,
        )

        self.large_box = Box.objects.create(
            name="Large Box",
            length=70.00,
            width=50.00,
            height=40.00,
            max_weight=20.00,
            cost=90.00,
        )

        self.order = Order.objects.create()

        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=1,
        )

    def test_recommend_box(self):
        response = self.client.post(
            f"/api/orders/{self.order.id}/recommend-box/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )
        self.assertEqual(
            response.data["recommended_box"]["name"],
            "Small Box",
        )

        self.order.refresh_from_db()

        self.assertEqual(
            self.order.box,
            self.small_box,
        )

    def test_order_not_found(self):
        response = self.client.post(
            "/api/orders/999/recommend-box/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_no_suitable_box(self):
        self.product.weight = 50
        self.product.save()

        response = self.client.post(
            f"/api/orders/{self.order.id}/recommend-box/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

        self.assertEqual(
            response.data["error"],
            "No suitable box found for this order.",
        )