from django.urls import path
from . import views 

urlpatterns = [
    path('', views.index),
    path('about/', views.about),
    path('Blog/', views.Blog),
    path('cart/', views.cart),
    path('Categories/', views.Categories),
    path('checkout/', views.checkout),
    path('contact/', views.contact),
    path('Footer/', views.Footer),
    path('headerDesign/', views.headerDesign),
    path('Topheader/', views.Topheader),
    path('Navbar/', views.Navbar),
    path('Products/', views.Products),
    path('shopdetail/', views.shopdetail),
    path('shop/', views.shop),
    path('Slider/', views.Slider),
    path('wishlist/', views.wishlist)
]