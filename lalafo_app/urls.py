from .views import CategoryListView, ProductListView
from django.urls import path


urlpatterns = [
    path('category/', CategoryListView.as_view(), name='category_list'),
    path('product/', ProductListView.as_view(), name='product_list'),

    ]