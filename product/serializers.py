from rest_framework.serializers import ModelSerializer
from .models import ProductModel, CategoryModel


class GetAllProductSerializer(ModelSerializer):
    class Meta:
        model = ProductModel
        fields = "__all__"
        depth = 1


class GetAllCategorySerializer(ModelSerializer):
    class Meta:
        model = CategoryModel
        fields = "__all__"


class ProductSerializer(ModelSerializer):
    class Meta:
        model = ProductModel
        fields = "__all__"
        read_only_fields = ["product_id", "created_at", "updated_at", "seller"]


class CategorySerializer(ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)

    class Meta:
        model = CategoryModel
        fields = ["category_id", "category_name", "products"]
        read_only_fields = ["category_id"]
