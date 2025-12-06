from django.urls import path
from .views import (CategoryViewSet, ProductViewSet, ProductCreateViewSet,
                    ProductDetailViews, ProductUpdateViews, ProductDeleteView)


urlpatterns = [
    path('category/', CategoryViewSet.as_view(), name='category_list'),
    path('', ProductViewSet.as_view(), name='product_list'),
    path('create/', ProductCreateViewSet.as_view(), name='product_create'),
    path('<int:pk>', ProductDetailViews.as_view(), name='product_detail'),
    path('<int:pk>/update', ProductUpdateViews.as_view(), name='product_update'),
    path('<int:pk>/delete', ProductDeleteView.as_view(), name='product_delete')

]