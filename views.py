from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Product, Category, ProductOrder ,Profile
from django.shortcuts import render, redirect
from django.contrib import messages



def index(request):
    products = Product.objects.all()
    best_sellers = Product.objects.filter(is_best_seller=True)
    new_products = Product.objects.filter(is_new=True)
    return render(request, 'myapp/index.html', {
        'best_sellers': best_sellers,
        'new_products': new_products,
        'products': products,
    })


def all_products(request):
    categories = Category.objects.prefetch_related('products').all()
    return render(request, 'myapp/products.html', {'categories': categories})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'myapp/detail.html', {'product': product})


# ✔ ذخیره فقط با یک کلیک
def save_order(request, product_id):
    if request.method == "POST":
        ProductOrder.objects.create(
            product_id=product_id,
            size=request.POST.get("size"),
            color=request.POST.get("color"),
            quantity=request.POST.get("quantity")
        )
        return redirect("product_detail", product_id=product_id)
from django.db.models import Q

def search(request):
    query = request.GET.get("q", "")

    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query)
    ) if query else []

    return render(request, "myapp/search.html", {
        "query": query,
        "products": products
    })

def rules(request):
    return render(request, 'myapp/rules.html')

def questions(request):
    return render(request, 'myapp/q.html')

#-------------------------------------------------



def login(request):
    if request.method == "POST":
        nameI = request.POST.get("usersi")
        phoneI = request.POST.get("phonesi")
        pasI = request.POST.get("passi")
        
        Profile.objects.create(name=nameI, phone=phoneI, pas=pasI)
        messages.success(request, "اطلاعات شما ذخيره شد!")  # ← این خط پیام می‌سازد
        
        return redirect('/')  # بعد از ذخیره، صفحه رفرش شود
    return render(request, "myapp/signup.html")

#-------------------------------------------------------

def index_en(request):
    products = Product.objects.all()
    best_sellers = Product.objects.filter(is_best_seller=True)
    new_products = Product.objects.filter(is_new=True)
    return render(request, 'myapp/index - EN.html', {
        'best_sellers': best_sellers,
        'new_products': new_products,
        'products': products,
    })


def all_products_en(request):
    categories = Category.objects.prefetch_related('products').all()
    return render(request, 'myapp/products - EN.html', {'categories': categories})


def product_detail_en(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'myapp/detail - EN.html', {'product': product})


# ✔ ذخیره فقط با یک کلیک
def save_order_en(request, product_id):
    if request.method == "POST":
        ProductOrder.objects.create(
            product_id=product_id,
            size=request.POST.get("size"),
            color=request.POST.get("color"),
            quantity=request.POST.get("quantity")
        )
        return redirect("product_detail - EN", product_id=product_id)
from django.db.models import Q

def search_en(request):
    query = request.GET.get("q", "")

    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query)
    ) if query else []

    return render(request, "myapp/search - EN.html", {
        "query": query,
        "products": products
    })

def rules_en(request):
    return render(request, 'myapp/rules - EN.html')

def questions_en(request):
    return render(request, 'myapp/q - EN.html')


def login_en(request):
    if request.method == "POST":
        nameI = request.POST.get("usersi")
        phoneI = request.POST.get("phonesi")
        pasI = request.POST.get("passi")
        
        Profile.objects.create(name=nameI, phone=phoneI, pas=pasI)
        messages.success(request, "اطلاعات شما ذخيره شد!")  # ← این خط پیام می‌سازد
        
        return redirect('/')  # بعد از ذخیره، صفحه رفرش شود
    return render(request, "myapp/signup - EN.html")




