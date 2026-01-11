from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Product, Testimonial, Banner, SiteSetting, Order, OrderItem
from .cart import Cart
from django.views.decorators.http import require_POST

def home(request):
    banners = Banner.objects.all()
    categories = Category.objects.all()
    testimonials = Testimonial.objects.all()
    settings = SiteSetting.objects.first()
    latest_products = Product.objects.filter(is_available=True).order_by('-created_at')[:10]
    
    context = {
        'banners': banners,
        'categories': categories,
        'testimonials': testimonials,
        'settings': settings,
        'latest_products': latest_products,
        'cart': Cart(request),
    }
    return render(request, 'services/home.html', context)

def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = category.products.filter(is_available=True)
    settings = SiteSetting.objects.first()
    categories = Category.objects.all()
    
    context = {
        'category': category,
        'products': products,
        'settings': settings,
        'categories': categories,
        'cart': Cart(request),
    }
    return render(request, 'services/category_detail.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    settings = SiteSetting.objects.first()
    categories = Category.objects.all()
    
    context = {
        'product': product,
        'settings': settings,
        'categories': categories,
        'cart': Cart(request),
    }
    return render(request, 'services/product_detail.html', context)

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    return redirect('cart_detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')

def cart_detail(request):
    cart = Cart(request)
    settings = SiteSetting.objects.first()
    categories = Category.objects.all()
    return render(request, 'services/cart_detail.html', {
        'cart': cart, 
        'settings': settings,
        'categories': categories
    })

def checkout(request):
    cart = Cart(request)
    settings = SiteSetting.objects.first()
    categories = Category.objects.all()
    
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone_number = request.POST.get('phone_number')
        
        if full_name and phone_number:
            order = Order.objects.create(
                full_name=full_name,
                phone_number=phone_number,
                total_price=cart.get_total_price()
            )
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            cart.clear()
            return render(request, 'services/order_complete.html', {
                'order': order, 
                'settings': settings,
                'categories': categories
            })
            
    return render(request, 'services/checkout.html', {
        'cart': cart, 
        'settings': settings,
        'categories': categories
    })
