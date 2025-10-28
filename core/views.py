from django.http import JsonResponse
from django.views.generic import TemplateView, ListView, DetailView
from django.db.models import Q
from .models import Category, Product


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
