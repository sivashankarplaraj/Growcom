from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView, ListView, DetailView
from django.db.models import Q
from .models import Category, Product, Order, OrderItem, Customer
from .services import Cart
from .forms import CheckoutForm


class HomeView(TemplateView):
	template_name = "home.html"


def healthcheck(_request):
	return JsonResponse({"status": "ok"})


class CategoryListView(ListView):
	model = Category
	context_object_name = "categories"
	template_name = "catalog/category_list.html"


class CategoryDetailView(DetailView):
	model = Category
	context_object_name = "category"
	slug_field = "slug"
	slug_url_kwarg = "slug"
	template_name = "catalog/category_detail.html"

	def get_context_data(self, **kwargs):
		from django.core.paginator import Paginator
		ctx = super().get_context_data(**kwargs)
		products = self.object.products.all().order_by("name")
		paginator = Paginator(products, 12)
		page_number = self.request.GET.get("page")
		ctx["page_obj"] = paginator.get_page(page_number)
		return ctx


class ProductListView(ListView):
	model = Product
	context_object_name = "products"
	paginate_by = 12
	template_name = "catalog/product_list.html"

	def get_queryset(self):
		qs = Product.objects.select_related("category").order_by("name")
		q = self.request.GET.get("q")
		if q:
			qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
		return qs


class ProductDetailView(DetailView):
	model = Product
	context_object_name = "product"
	slug_field = "slug"
	slug_url_kwarg = "slug"
	template_name = "catalog/product_detail.html"

# Create your views here.


def cart_detail(request: HttpRequest) -> HttpResponse:
	cart = Cart(request)
	products = Product.objects.filter(id__in=cart.product_ids()).select_related("category")
	# Build display lines with computed totals
	lines = []
	total = Decimal("0.00")
	for p in products:
		qty = cart.get_qty(p.id)
		line_total = (p.price or Decimal("0.00")) * qty
		total += line_total
		lines.append({
			"product": p,
			"qty": qty,
			"line_total": line_total,
		})
	ctx = {"lines": lines, "total": total}
	return render(request, "cart/cart.html", ctx)


@require_POST
def cart_add(request: HttpRequest, product_id: int) -> HttpResponse:
	product = get_object_or_404(Product, id=product_id)
	qty = int(request.POST.get("qty", 1))
	qty = max(1, min(qty, 99))
	cart = Cart(request)
	cart.add(product.id, qty)
	messages.success(request, f"Added {qty} × {product.name} to cart")
	return redirect("core:cart_detail")


@require_POST
def cart_update(request: HttpRequest, product_id: int) -> HttpResponse:
	product = get_object_or_404(Product, id=product_id)
	qty = int(request.POST.get("qty", 1))
	qty = max(1, min(qty, 99))
	cart = Cart(request)
	cart.update(product.id, qty)
	messages.info(request, f"Updated {product.name} quantity to {qty}")
	return redirect("core:cart_detail")


@require_POST
def cart_remove(request: HttpRequest, product_id: int) -> HttpResponse:
	product = get_object_or_404(Product, id=product_id)
	cart = Cart(request)
	cart.remove(product.id)
	messages.warning(request, f"Removed {product.name} from cart")
	return redirect("core:cart_detail")


@login_required
def checkout(request: HttpRequest) -> HttpResponse:
	cart = Cart(request)
	if not cart.product_ids():
		messages.info(request, "Your cart is empty.")
		return redirect("core:cart_detail")

	# Compute lines and total for display and order creation
	products = Product.objects.filter(id__in=cart.product_ids()).select_related("category")
	lines = []
	total = Decimal("0.00")
	for p in products:
		qty = cart.get_qty(p.id)
		line_total = (p.price or Decimal("0.00")) * qty
		total += line_total
		lines.append({"product": p, "qty": qty, "line_total": line_total})

	# Prefill from existing Customer profile if present
	initial = {}
	customer = getattr(request.user, "customer", None)
	if customer:
		initial = {
			"full_name": request.user.get_full_name() or request.user.get_username(),
			"email": request.user.email,
			"phone": customer.phone,
			"address": customer.address,
			"city": customer.city,
			"pincode": customer.pincode,
		}

	if request.method == "POST":
		form = CheckoutForm(request.POST)
		if form.is_valid():
			# Update or create customer profile
			cust, _ = Customer.objects.get_or_create(user=request.user)
			cust.phone = form.cleaned_data["phone"]
			cust.address = form.cleaned_data["address"]
			cust.city = form.cleaned_data["city"]
			cust.pincode = form.cleaned_data["pincode"]
			cust.save()

			# Optionally update basic user info
			request.user.email = form.cleaned_data["email"]
			request.user.save(update_fields=["email"])

			# Create order and order items
			order = Order.objects.create(user=request.user, total_amount=total, status=Order.Status.PENDING)
			for line in lines:
				OrderItem.objects.create(
					order=order,
					product=line["product"],
					quantity=line["qty"],
					price=line["product"].price,
				)

			# Clear the cart
			cart.clear()
			messages.success(request, f"Order #{order.id} created. Proceeding to payment…")
			return redirect("core:payment_pending", order_id=order.id)
	else:
		form = CheckoutForm(initial=initial)

	ctx = {"form": form, "lines": lines, "total": total}
	return render(request, "checkout/checkout.html", ctx)


@login_required
def payment_pending(request: HttpRequest, order_id: int) -> HttpResponse:
	order = get_object_or_404(Order, id=order_id, user=request.user)
	return render(request, "checkout/pending.html", {"order": order})
