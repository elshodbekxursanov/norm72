from django.shortcuts import render, get_object_or_404
from .models import Category,Product

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category_list.html', {'categories': categories})


def category_detail(request, id):
    category = get_object_or_404(Category, id=id)
    products = Product.objects.filter(category=category)

    return render(request, 'category_detail.html', {
        'category': category,
        'products': products
    })


