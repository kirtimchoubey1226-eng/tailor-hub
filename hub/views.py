from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import SignupForm, ShopForm, OrderForm, UpdateForm
from .models import Shop, Order, Task, Goal
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db.models import Q
from django.forms import DateTimeField
from django.utils import timezone

def home(request):
    q = request.GET.get("q", "")
    return render(request, "home.html", {"shops": Shop.objects.filter(area__icontains=q), "q": q})

def form_page(request, form, title):
    return render(request, "form.html", {"form": form, "title": title})

def signup(request):
    form = SignupForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("home")
    return form_page(request, form, "Create account")

@login_required
def my_shop(request):
    if not request.user.is_tailor:
        raise PermissionDenied
    shop = Shop.objects.filter(owner=request.user).first() or Shop(owner=request.user)
    form = ShopForm(request.POST or None, instance=shop)
    if form.is_valid():
        form.save()
        return redirect("home")
    return form_page(request, form, "My shop")

@login_required
def new_order(request, shop_id):
    shop = get_object_or_404(Shop, pk=shop_id)
    form = OrderForm(request.POST or None, instance=Order(customer=request.user, shop=shop))
    if form.is_valid():
        form.save()
        return redirect("orders")
    return form_page(request, form, f"Request from {shop.name}")

@login_required
def orders(request):
    u = request.user
    found = Order.objects.filter(shop__owner=u) if u.is_tailor else Order.objects.filter(customer=u)
    return render(request, "orders.html", {"orders": found.order_by("-id")})

@login_required
def update_order(request, pk):
    order = get_object_or_404(Order, pk=pk, shop__owner=request.user)
    form = UpdateForm(request.POST or None, instance=order)
    if form.is_valid():
        saved = form.save(commit=False)
        if saved.status == "Requested" and saved.price is not None:
            saved.status = "Quoted"
        saved.save()
        return redirect("orders")
    return form_page(request, form, f"Order #{order.pk}")

@require_POST
@login_required
def offer(request, pk):
    order = get_object_or_404(Order, pk=pk)
    action = request.POST.get("action")
    if order.customer == request.user and order.status == "Quoted" and order.price is not None:
        if action == "accept":
            order.status = "Agreed"
        elif action == "counter" and order.counter_price is None:
            amount = request.POST.get("amount", "")
            if amount.isdecimal() and 0 < int(amount) <= 1000000:
                order.counter_price, order.status = int(amount), "Countered"
    elif order.shop.owner == request.user and order.status == "Countered":
        if action == "accept":
            order.price, order.status = order.counter_price, "Agreed"
        elif action == "decline":
            order.status = "Quoted"
    order.save()
    return redirect("orders")

@login_required
def today(request):
    if not request.user.is_tailor:
        raise PermissionDenied
    day, mine = timezone.localdate(), Task.objects.filter(user=request.user)
    if request.method == "POST":
        action, pk = request.POST.get("action"), request.POST.get("id", "")
        text = request.POST.get("text", "").strip()
        task = mine.filter(pk=pk).first() if pk.isdecimal() else None
        if action == "add" and text:
            p = request.POST.get("priority")
            Task.objects.create(user=request.user, title=text[:120], day=day,
                                priority=int(p) if p in ("1", "2", "3") else 2)
        elif action == "goal":
            Goal.objects.update_or_create(user=request.user, day=day, defaults={"text": text[:160]})
        elif action == "tick" and task:
            task.done, task.day = not task.done, day
            task.save()
        elif action == "delete" and task:
            task.delete()
        return redirect("today")
    tasks = mine.filter(Q(done=False) | Q(day=day)).order_by("done", "priority", "id")
    done = sum(t.done for t in tasks)
    return render(request, "today.html", {"tasks": tasks, "done": done, "total": len(tasks),
        "goal": Goal.objects.filter(user=request.user, day=day).first(), "day": day})

@require_POST
@login_required
def change(request, pk):
    order = get_object_or_404(Order, pk=pk)
    action = request.POST.get("action")
    customer = order.customer == request.user and order.status != "Delivered"
    if action == "modify" and customer:
        order.modification = request.POST.get("text", "").strip()[:400]
    elif action == "pickup" and customer and order.status in ("Agreed", "Stitching", "Ready"):
        try:
            when = DateTimeField().clean(request.POST.get("when"))
        except ValidationError:
            when = None
        if when and when > timezone.now():
            order.pickup_at = when
        else:
            messages.error(request, "Choose a pickup date and time in the future.")
    elif action == "handled" and order.shop.owner == request.user:
        order.modification = ""
    order.save()
    return redirect("orders")

@login_required
def delete_account(request):
    wrong = False
    if request.method == "POST":
        if request.user.check_password(request.POST.get("password", "")):
            user = request.user
            logout(request)
            user.delete()  # also removes this person's shop, orders, tasks and goals
            messages.success(request, "Your account has been deleted.")
            return redirect("home")
        wrong = True
    return render(request, "delete.html", {"wrong": wrong})
