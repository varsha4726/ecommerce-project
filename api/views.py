from django.http import JsonResponse
from .models import Product, Cart
import json
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from .models import Order

#GET PRODUCTS
def get_products(request):
    products = list(Product.objects.values())
    return JsonResponse(products, safe=False)


#ADD TO CART
@csrf_exempt
def add_to_cart(request):
    data = json.loads(request.body)
    product_id = data.get("product_id")

    product = Product.objects.get(id=product_id)
    Cart.objects.create(product=product)

    return JsonResponse({"message": "Added to cart"})


#CHECKOUT
@csrf_exempt
def checkout(request):
    print("New Order Received!")  

    return JsonResponse({"message": "Order placed"})

#user registration
@csrf_exempt
def register(request):
    data = json.loads(request.body)

    username = data.get("username")
    password = data.get("password")

    if User.objects.filter(username=username).exists():
        return JsonResponse({"message": "User already exists"})

    User.objects.create_user(username=username, password=password)

    return JsonResponse({"message": "User registered"})

#login
@csrf_exempt
def login(request):
    data = json.loads(request.body)

    username = data.get("username")
    password = data.get("password")

    print(username, password)  # 🔥 debug

    user = authenticate(username=username, password=password)

    if user is not None:
        return JsonResponse({"message": "Login Success"})
    else:
        return JsonResponse({"message": "Invalid Credentials"})

@csrf_exempt
def view_cart(request):
    cart_items = Cart.objects.select_related('product').all()

    data = []
    for item in cart_items:
        data.append({
            "id": item.id,
            "product_name": item.product.name,
            "price": item.product.price
        })

    return JsonResponse(data, safe=False)

#chechkout
@csrf_exempt
def checkout(request):
    cart_items = Cart.objects.all()

    for item in cart_items:
        Order.objects.create(product=item.product)

    cart_items.delete()

    print("🛒 New Order Received!")

    return JsonResponse({"message": "Order placed"})

