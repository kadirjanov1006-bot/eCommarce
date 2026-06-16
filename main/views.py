from django.shortcuts import render,redirect
from .models import Product,Category


# Create your views here.


def about(request):
    return render(request,'main/about.html')

def main(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    context = {
        'products': products,
        'categories': categories
    }
    return render(request,'main/index.html',context)

def product_detail(request, id):
    product = Product.objects.get(id=id)
    context = {
        'product': product
    }
    return render(request,'main/product_detail.html',context)

def create_product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        price = request.POST.get('price')
        color = request.POST.get('color')

        image = request.FILES.get('image')

        category = Category.objects.get(id=category_id)

        product = Product(name=name, description=description, category=category, price=price, color=color)
        if image:
            product.image = image
        product.save()
        return redirect('main')

    categories = Category.objects.all()
    context = {
        'categories': categories
    }
    return render(request,'main/create_product.html',context)


def create_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')

        category = Category(name=name)
        if image:
            category.image = image
        category.save()
        return redirect('main')

    return render(request,'main/create_category.html')

def update_product(request, id):
    product = Product.objects.get(id=id)
    
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        category_id = request.POST.get('category')
        product.price = request.POST.get('price')
        product.color = request.POST.get('color')
        image = request.FILES.get('image')
        if image:
            product.image = image
        
        category = Category.objects.get(id=category_id)
        product.category = category
        
        product.save()
        return redirect('main')

    categories = Category.objects.all()
    context = {
        'product': product,
        'categories': categories
    }
    return render(request,'main/update_product.html',context)

def update_category(request, id):
    category = Category.objects.get(id=id)
    
    if request.method == 'POST':
        category.name = request.POST.get('name')
        image = request.FILES.get('image')
        if image:
            category.image = image
        category.save()
        return redirect('main')

    context = {
        'category': category
    }
    return render(request,'main/update_category.html',context)