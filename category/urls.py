from django.urls import path
from .views import product_page
from .views import get_store,create_store,get_category,create_category,get_product,create_product,get_products,update_product,delete_product
urlpatterns = [
path('store',get_store,name='get_store'),
path('create',create_store,name='create_store'),
path('category',get_category,name='get_category'),
path('create',create_category,name='create_category'),
path('product',get_product,name='get_product'),
path('create',create_product,name='create_product'),
path('product/<int:pk>',get_products,name='get_product'),
path('update/<int:pk>',update_product,name='update_product'),
path('delete/<int:pk>',delete_product,name='delete_product'),
path('product/<int:pk>/',product_page),




]
