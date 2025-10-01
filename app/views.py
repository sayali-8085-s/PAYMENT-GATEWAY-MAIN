from django.shortcuts import render, redirect, get_object_or_404
from .forms import ItemForm
from .models import Item

# Landing Page + Search
def landing(request):
    search_query = request.GET.get("search", "")
    if search_query:
        items = Item.objects.filter(name__icontains=search_query)
    else:
        items = Item.objects.all()

    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('landing')
    else:
        form = ItemForm()

    return render(request, "landing.html", {"fm": form, "item": items})


# Update Item
def edit_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == "POST":
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect("landing")
    else:
        form = ItemForm(instance=item)
    return render(request, "edit.html", {"fm": form})


# Delete Item
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.delete()
    return redirect("landing")


# Add to Cart
def addtocard(request, pk):
    cart = request.session.get("cart", [])
    cart.append(pk)
    request.session["cart"] = cart
    return redirect("card")


# Show Cart + Total
def card(request):
    cart = request.session.get("cart", [])
    items = []
    total = 0

    for item_id in cart:
        product = Item.objects.get(id=item_id)
        items.append(product)
        total += product.price

    return render(request, "card.html", {"data": items, "count": len(items), "total": total})


# Remove Item from Cart
def remove(request, pk):
    cart = request.session.get("cart", [])
    if pk in cart:
        cart.remove(pk)
        request.session["cart"] = cart
    return redirect("card")


# Payment (dummy)
def payment(request):
    request.session["cart"] = []  # Empty cart after payment
    return render(request, "payment.html")
