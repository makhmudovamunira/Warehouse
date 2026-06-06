from product.models import Product, Material, ProductMaterial, Warehouse
from rest_framework import serializers
from django.db.models import Q
from django.core.exceptions import ValidationError
from rest_framework.response import Response


class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['product_name', 'product_code']


class MaterialListCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Material
        fields = ['material_name']



class PrMaterialListCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductMaterial
        fields = ['product_id', 'material_id', 'quantity']

    def validate(self, data):
        material_id = data['material_id']
        product_id= data['product_id']
        if ProductMaterial.objects.filter(Q(material_id=material_id) & Q(product_id=product_id)).exists():
            j = {
                "success": False,
                "message":"Bu materialni qo'shdingiz, bitta mahsulotga bir marta qo'shish mumkin"
            }
            raise ValidationError(data)

        return data



    def update(self, instance, validated_data):
        instance.product_id = validated_data.get(
            "product_id",
            instance.product_id
        )

        instance.material_id = validated_data.get(
            "material_id",
            instance.material_id
        )
        instance.quantity = validated_data.get(
            "quantity",
            instance.quantity
        )

        instance.save()

        return instance


class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = ['material_id','remainder','price']

    def update(self, instance, validated_data):
        instance.material_id = validated_data.get(
            "material_id",
            instance.material_id
        )

        instance.remainder = validated_data.get(
            "remainder",
            instance.remainder
        )
        instance.price = validated_data.get(
            "price",
            instance.price
        )

        instance.save()

        return instance


# class OrderSerializer(serializers.Serializer):
#     product_code = serializers.CharField(required=True)
#     quantity = serializers.IntegerField(required=True)

