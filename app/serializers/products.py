# create a serailizer for the product model
from rest_framework import serializers

from app.models.products import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "image", "stock", "password", "is_active",
                  "created_at", "updated_at"]

        def validate_price(self, value):
            if value < 0:
                raise serializers.ValidationError("Price must be a positive number.")
            return value
        

