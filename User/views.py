from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from .models import User_profile
from product.models import Product, Basket

def register_user(request):
    
    if request.user.is_authenticated:
        return render(request, 'index.html')
    
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        email = request.POST.get("email")
        password = request.POST.get("password")   
        
        if User_profile.objects.filter(email=email).exists():
            return render(request, 'register.html')
        
        try:
            user = User_profile.objects.create_user(
                
                email=email,
                first_name=first_name,
                password=password
            )
            return render(request, "login.html")
        except Exception as e:
            print(e)
            
            return render(request, 'register.html')    
    else:
        return render(request, 'register.html')



def login_user(request):
    
    if request.user.is_authenticated:
        return render(request, 'index.html')
    
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")  
        
        user = authenticate(request, email=email, password=password)
        
        if user is not None:
            login(request, user)
            return render(request, 'index.html')
        
        return render(request, 'login.html')
    else:
        return render(request, 'login.html')
    

def logout_user(request):
    logout(request)
    
    return render(request, 'index.html')

def index(request):
    product = Product.objects.all()
    
    if request.user.is_authenticated:
        user_product_count = Basket.objects.filter(user=request.user).count()
    else:
        user_product_count = None    
    
    return render(request, 'index.html', {'products': product, "user_product_count": user_product_count})