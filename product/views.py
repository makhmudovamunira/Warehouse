from rest_framework.views import APIView
from rest_framework.generics import ListAPIView, CreateAPIView,ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.permissions import  AllowAny
from product.models import Product, Material, ProductMaterial, Warehouse
from product.serializers import ProductListSerializer, MaterialListCreateSerializer, PrMaterialListCreateSerializer,\
WarehouseSerializer
from .services import WarehouseService
from rest_framework.response import Response

class ProductListView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializer

class ProductCreateView(CreateAPIView):
   serializer_class = ProductListSerializer

class MaterialListCreateApiView(ListCreateAPIView):
    queryset = Material.objects.all()
    serializer_class = MaterialListCreateSerializer

class PrMaterialListCreateApiView(ListCreateAPIView):
    queryset = ProductMaterial.objects.all()
    serializer_class = PrMaterialListCreateSerializer

class PrMaterialUpdate(RetrieveUpdateDestroyAPIView):
    queryset = ProductMaterial.objects.all()
    serializer_class = PrMaterialListCreateSerializer

class WarehouseListCreateApiView(ListCreateAPIView):
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer

class WarehouseRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer


# class OrderAPIView(APIView):
#     serializer_class = OrderSerializer
#
# def calculation():
#     # data = {
#     #     pr_code= 1515
#     #     quantity = 13
#     # }
#     total_mato = Warehouse.objects.filter(
#         material_id__material_name__iexact="Mato"
#     ).aggregate(
#         total=Sum("remainder")
#     )["total"]
#     print(total_mato)
#
#     total_ip = Warehouse.objects.filter(
#         material_id__material_name__iexact="Ip"
#     ).aggregate(
#         total=Sum("remainder")
#     )["total"]
#     print(total_ip)
#
#     total_zamok = Warehouse.objects.filter(
#         material_id__material_name__iexact="Zamok"
#     ).aggregate(
#         total=Sum("remainder")
#     )["total"]
#     print(total_zamok)
#
#     total_zamok = Warehouse.objects.filter(
#         material_id__material_name__iexact="Tugma"
#     ).aggregate(
#         total=Sum("remainder")
#     )["total"]
#     print(total_zamok)
#
#     for item in data:
#         product_code = item['product_code']
#         product_qty = item['quantity']
#         product = Product.objects.filter(product_code=product_code).first().product_name
#
#         if  product.lower() == "koylak":
#             mato_qty=ProductMaterial.objects.filter(Q(material_id__material_name__iexact =mato) & Q(product_id__product_name__iexact='koylak')).first().quantity
#             need_total_mato = mato_qty * product_qty
#             if need_total_mato <= total_mato:
#


class WarehouseCalculationAPIView(APIView):

    def post(self, request):
        data = request.data

        service = WarehouseService()
        result = []

        for item in data:
            product_code = item["product_code"]
            qty = item["quantity"]

            product = Product.objects.get(product_code=product_code)

            materials = ProductMaterial.objects.filter(product_id=product)

            product_result = []

            for pm in materials:
                required_qty = pm.quantity * qty

                allocated = service.allocate(
                    pm.material_id,
                    required_qty
                )

                product_result.extend(allocated)

            result.append({
                "product_name": product.product_name,
                "product_qty": qty,
                "product_materials": product_result
            })

        return Response({"result": result})





