from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, get_list_or_404
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticatedOrReadOnly,
    IsAuthenticated,
)
from permissions import IsAuthenticatedAndSeller

from .models import ProductModel, SellerProfile, CategoryModel
from .serializers import (
    GetAllProductSerializer,
    ProductSerializer,
    CategorySerializer,
    GetAllCategorySerializer,
)

# Create your views here.


class GetAllProducts(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticatedAndSeller]

    def get_queryset(self):
        try:
            return get_list_or_404(ProductModel)
        except ValidationError as e:
            return JsonResponse({"details": e.message})

    def get(self, request):
        queryset = self.get_queryset()
        serialized_data = GetAllProductSerializer(
            queryset,
            many=True,
            context={"request": request},
        )
        return Response(serialized_data.data, status=status.HTTP_200_OK)

    def post(self, request):
        queryset = request.data
        serialized_data = ProductSerializer(data=queryset)
        if serialized_data.is_valid():
            seller_profile = SellerProfile.objects.get(id=request.user.id)
            serialized_data.save(seller=seller_profile)
            return Response(
                serialized_data.data,
                status=status.HTTP_201_CREATED,
            )
        return Response(
            serialized_data.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )


class ProductApiView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticatedAndSeller]

    def get_product_set(self, product_id):

        return get_object_or_404(ProductModel, pk=product_id)

    def get(self, request, product_id):
        try:
            product_instance = self.get_product_set(product_id)
        except ValidationError:
            return Response({"details": "enter a valid uuid"})

        serializer = ProductSerializer(product_instance)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )

    def put(self, request, product_id):
        try:
            queryset = self.get_product_set(product_id)
        except ValidationError:
            return Response({"details": "enter a valid uuid"})
        serialized_data = ProductSerializer(
            instance=queryset, data=request.data)
        if serialized_data.is_valid():
            seller_profile = SellerProfile.objects.get(id=request.user.id)
            serialized_data.save(seller=seller_profile)
            return Response(
                serialized_data.data,
                status=status.HTTP_200_OK,
            )
        return Response(
            serialized_data.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, product_id):
        try:
            queryset = self.get_product_set(product_id)
        except ValidationError:
            return Response({"details": "enter a valid uuid"})
        queryset.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class GetAllCategoryApiView(APIView):

    def get_queryset(self):
        try:
            return get_list_or_404(CategoryModel)
        except ValidationError as e:
            return JsonResponse({"details": e.message})

    def get(self, request):
        serialized_data = GetAllCategorySerializer(
            self.get_queryset(), many=True)
        return Response(serialized_data.data, status=status.HTTP_200_OK)

    def post(self, request):
        queryset = request.data
        serialized_data = GetAllCategorySerializer(queryset)
        if serialized_data.is_valid():
            serialized_data.save()
            return Response(status=status.HTTP_201_CREATED)
        return Response(serialized_data.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryApiView(APIView):

    def get_queryset(self, category_id):
        return get_object_or_404(CategoryModel, pk=category_id)

    def get(self, request, category_id):
        try:
            category_instance = self.get_queryset(category_id)
        except ValidationError:
            return Response({"details": "enter a valid uuid"})
        except CategoryModel.DoesNotExist:
            return Response(
                {"details": "item does not exist"},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = CategorySerializer(category_instance)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )

    def put(self, request, category_id):

        try:
            queryset = self.get_queryset(category_id)
        except ValidationError:
            return Response({"details": "enter a valid uuid"})
        except CategoryModel.DoesNotExist:
            return Response(
                {"details": "item does not exist"},
                status=status.HTTP_404_NOT_FOUND,
            )
        serialized_data = CategorySerializer(
            instance=queryset, data=request.data)
        if serialized_data.is_valid():
            return Response(
                serialized_data.data,
                status=status.HTTP_200_OK,
            )
        return Response(
            serialized_data.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, category_id):
        try:
            queryset = self.get_queryset(category_id)
        except ValidationError:
            return Response({"details": "enter a valid uuid"})
        except CategoryModel.DoesNotExist:
            return Response(
                {"details": "item does not exist"}, status=status.HTTP_404_NOT_FOUND
            )

        queryset.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
