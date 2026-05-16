from django.shortcuts import render, get_object_or_404, redirect
from .models import Product


# Home Page
def home(request):
    products = Product.objects.all()

    return render(request, 'home.html', {
        'products': products
    })


# Product Detail Page
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    return render(request, 'product_detail.html', {
        'product': product
    })


# Add To Cart
def add_to_cart(request, id):

    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart

    return redirect('cart')


# Cart Page
def cart(request):

    cart = request.session.get('cart', {})

    cart_items = []
    total = 0

    for key, quantity in cart.items():

        product = Product.objects.get(id=key)

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })
