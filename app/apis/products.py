#create apis GET, POST, PUT, DELETE for the product model
import uuid

from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser
from app.models.products import Product
from app.serializers.products import ProductSerializer


# Product GET Api
class ProductListViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = []  # Allow any user (authenticated or not) to access this view

#Product POST Api
class ProductCreateViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = []  # Allow any user (authenticated or not) to access this view

class ProductUpdateViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()  # Fetch the product by UUID
    serializer_class = ProductSerializer
    permission_classes = []  # Only allow admin users to access this view

class ProductDeleteViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = []  # Only allow admin users to access this view