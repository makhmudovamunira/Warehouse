from django.db.models import Sum
from .models import Product, ProductMaterial, Warehouse


class WarehouseService:

    def __init__(self):
        self.used = {}  # material_id -> used qty per batch tracking

    def get_available(self, warehouse):
        used_qty = self.used.get(warehouse.id, 0)
        return max(warehouse.remainder - used_qty, 0)

    def allocate(self, material, required_qty):
        warehouses = Warehouse.objects.filter(
            material_id=material
        ).order_by('id')

        result = []

        remaining = required_qty

        for w in warehouses:
            available = w.remainder - self.used.get(w.id, 0)

            if available <= 0:
                continue

            take = min(available, remaining)

            self.used[w.id] = self.used.get(w.id, 0) + take

            result.append({
                "warehouse_id": w.id,
                "material_name": w.material_id.material_name,
                "qty": take,
                "price": w.price
            })

            remaining -= take

            if remaining == 0:
                break

        if remaining > 0:
            result.append({
                "warehouse_id": None,
                "material_name": material.material_name,
                "qty": remaining,
                "price": None
            })

        return result