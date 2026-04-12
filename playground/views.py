from django.shortcuts import render
from django.db import transaction, connection
from django.contrib.contenttypes.models import ContentType
from store.models import Product, Collection, Order, OrderItem
from tags.models import TaggedItem

def say_hello(request):
    result = Product.objects.raw('SELECT * FROM store_product')
    
    with connection.cursor() as cursor:
        cursor.execute("")
    return render(request, 'hello.html', {'name': 'Kamil', 'products': list(result)})