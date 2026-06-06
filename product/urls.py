from .views import ProductCreateView, ProductListView, MaterialListCreateApiView,PrMaterialListCreateApiView,\
PrMaterialUpdate,WarehouseListCreateApiView, WarehouseRetrieveUpdateDestroyAPIView, WarehouseCalculationAPIView
from django.urls import path


urlpatterns = [
    path('product/', ProductListView.as_view(), name='list'),
    path('product/create/', ProductCreateView.as_view(), name='create'),
    path('material/', MaterialListCreateApiView.as_view(), name='list'),
    path('productmaterial/', PrMaterialListCreateApiView.as_view(), name='list'),
    path('productmaterial/update/<int:pk>/', PrMaterialUpdate.as_view(), name='update'),

    path('partion/', WarehouseListCreateApiView.as_view(), name='list'),
    path('partion/updatedelete/<int:pk>/', WarehouseRetrieveUpdateDestroyAPIView.as_view(), name='updatedelete'),


    path("calculate/", WarehouseCalculationAPIView.as_view()),
]