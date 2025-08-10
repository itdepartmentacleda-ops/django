from urllib import request
from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):    
    return render(request, 'freshshop/index.html')

def about(request):    
    return render(request, 'freshshop/about.html')

def Blog(request):    
    return render(request, 'freshshop/Blog.html')

def cart(request):    
    return render(request, 'freshshop/cart.html')

def Categories(request):    
    return render(request, 'freshshop/Categories.html')

def checkout(request):    
    return render(request, 'freshshop/checkout.html')

def contact(request):    
    return render(request, 'freshshop/contact-us.html')

def Footer(request):    
    return render(request, 'freshshop/Footer.html')

def headerDesign(request):    
    return render(request, 'freshshop/headerDesign.html')

def Topheader(request):    
    return render(request, 'freshshop/Topheader.html')

def Navbar(request):    
    return render(request, 'freshshop/Navbar.html')

def Products(request):    
    return render(request, 'freshshop/Products.html')

def shopdetail(request):    
    return render(request, 'freshshop/shop-detail.html')

def shop(request):    
    return render(request, 'freshshop/shop.html')

def Slider(request):    
    return render(request, 'freshshop/Slider.html')

def wishlist(request):    
    return render(request, 'freshshop/wishlist.html')

