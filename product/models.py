from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from uuid import uuid4
from accounts.models import SellerProfile, UserProfile

# Create your models here.


class CategoryModel(models.Model):
    category_id = models.UUIDField(primary_key=True, default=uuid4)
    category_name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.category_name


class ProductModel(models.Model):
    product_id = models.UUIDField(primary_key=True, default=uuid4)
    product_name = models.CharField(max_length=255)
    product_category = models.ManyToManyField(
        to=CategoryModel,
        related_name="products",
    )
    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE)
    product_rating = models.FloatField(
        validators=[
            MinValueValidator(0.0, message="rating can't be below 0"),
            MaxValueValidator(5.0, message="rating can't be above 5"),
        ],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
