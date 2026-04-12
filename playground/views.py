from django.shortcuts import render
from django.db.models import DecimalField, Value, F, Func, Count, ExpressionWrapper
from django.db.models.functions import Concat
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from store.models import Product, OrderItem, Order, Customer

def say_hello(request):
    discounted = ExpressionWrapper(F('unit_price') * 0.8, output_field=DecimalField())
    result = Product.objects.annotate(
        discounted_price=discounted
    )
    
    return render(request, 'hello.html', {'name': 'Kamil', 'products': list(result)})