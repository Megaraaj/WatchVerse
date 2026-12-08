
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product, Cart, Order
from .serializers import ProductSerializer, CartSerializer


# 1. Home Page
def home(request):
    search = request.GET.get('search')
    brand = request.GET.get('brand')

    products = Product.objects.all()

    if search:
        products = products.filter(name__icontains=search)

    if brand:
        products = products.filter(brand__icontains=brand)

    return render(request, 'home.html', {
        'products': products
    })


# 2. Product List API
@api_view(['GET'])
def product_list_api(request):
    products = Product.objects.all()

    serializer = ProductSerializer(products, many=True)

    return Response(serializer.data)


# 3. Cart List API
@api_view(['GET'])
def cart_list_api(request):
    cart = Cart.objects.all()

    serializer = CartSerializer(cart, many=True)

    return Response(serializer.data)


# 4. Product Details
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    return render(request, 'product_detail.html', {
        'product': product
    })


# 5. Add Product to Cart
@login_required(login_url='/login/')
def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('/cart/')


# 6. Remove Product from Cart
@login_required(login_url='/login/')
def remove_from_cart(request, id):
    cart_item = get_object_or_404(
        Cart,
        id=id,
        user=request.user
    )

    cart_item.delete()

    return redirect('/cart/')


# 7. Cart Page
@login_required(login_url='/login/')
def cart_page(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


# 8. Checkout
@login_required(login_url='/login/')
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect('/cart/')

    total = 0

    for item in cart_items:
        Order.objects.create(
            user=request.user,
            product=item.product,
            quantity=item.quantity
        )

        total += item.product.price * item.quantity

    cart_items.delete()

    return render(request, 'order_success.html', {
        'total': total
    })


# 9. Order History
@login_required(login_url='/login/')
def order_history(request):
    orders = Order.objects.filter(user=request.user)

    return render(request, 'orders.html', {
        'orders': orders
    })


# 10. Profile Page
@login_required(login_url='/login/')
def profile(request):
    return render(request, 'profile.html')
