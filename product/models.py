from django.db import models

# IP = {
#     "product_name":"ip"
# }
# TUGMA={
#     "product_name":"tugma"
# }
#
# MATO = {
#     "product_name":"mato"
# }
# ZAMOK = {
#     "product_name":"zamok"
# }


# KOYLAK = {
#     "code":'1515',
#     "mato":0.8,
#     "ip":10,
#     "tugma":5
# }
#
# SHIM = {
#     "code":'1616',
#     "mato":1.4,
#     "zamok":1,
# }
#
# CODE = [KOYLAK['code'], SHIM['code']]



class Product(models.Model):
    id = models.BigAutoField(primary_key=True)
    product_name = models.CharField(max_length=100)
    product_code = models.CharField(max_length=15, unique=True)


class Material(models.Model):
    id = models.BigAutoField(primary_key=True)
    material_name = models.CharField(max_length=100)

class ProductMaterial(models.Model):
    id = models.BigAutoField(primary_key=True)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    material_id = models.ForeignKey(Material, on_delete=models.CASCADE)
    quantity = models.FloatField()

class Warehouse(models.Model):
    id = models.BigAutoField(primary_key=True)
    material_id = models.ForeignKey(Material, on_delete=models.CASCADE)
    remainder = models. IntegerField()
    price = models.DecimalField(decimal_places=2, max_digits=14)





