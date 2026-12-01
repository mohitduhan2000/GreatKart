from django.shortcuts import render, get_object_or_404
from store.models import Product
from category.models import Category


def store(request, category_slug=None):
    categories = Category.objects.all()
    products = Product.objects.filter(is_available=True)

    if category_slug:
        selected_category = get_object_or_404(
            Category,
            slug=category_slug
        )
        products = products.filter(category=selected_category)

    context = {
        'products': products,
        'categories': categories,
    }

    return render(request, 'store.html', context)

def product_detail(request, product_slug):
    single_product = get_object_or_404(
        Product,
        slug=product_slug,
        is_available=True
    )

    context = {
        'single_product': single_product
    }

    return render(request, 'product-detail.html', context)