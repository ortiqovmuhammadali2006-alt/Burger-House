from django.urls import path
from .views import home, product_by_category, product_detail, about_view


urlpatterns = [
    path('', home, name='home'),
    path('category/<slug:category_slug>/', product_by_category, name='by_products'),
    path('product-detail/<slug:slug>/', product_detail, name='product_detail'),
    path('about', about_view, name='about')
    
]