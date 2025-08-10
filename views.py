from django.shortcuts import render,get_object_or_404, redirect  # added redirect
from .models import products
from .forms import productForm 

def home(request):
    prod = products.objects.all()
    fm = productForm()

    if request.method == "POST":
        fm = productForm(request.POST)
        if fm.is_valid():
            fm.save()
            return redirect(home)  # make sure "success" is defined in your urls

    return render(request, 'electronics/home.html', {'prod': prod, 'fm': fm}) 

def edit_product(request, product_id):
    product_instance = get_object_or_404(products, id=product_id)
    
    if request.method == 'POST':
        form = productForm(request.POST, instance=product_instance)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = productForm(instance=products)
    
    return render(request, 'electronics/edit_product.html', {'form': form}) 


def delete_product(request, product_id):
    # Get the specific product instance or return 404
    product = get_object_or_404(products, id=product_id)
    
    if request.method == 'POST':
        # Delete the specific product instance
        product.delete()
        # Redirect to a success page or product list after deletion
        return redirect('home')  # Replace 'product_list' with your actual URL name
    
    # If not POST (likely GET), show confirmation page
    return render(request, 'electronics/delete_product.html', {'product': product})     

    


