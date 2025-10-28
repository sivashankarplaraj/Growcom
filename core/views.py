from django.http import HttpResponse, JsonResponse
from django.views.generic import TemplateView


class HomeView(TemplateView):
	template_name = "home.html"


def healthcheck(_request):
	return JsonResponse({"status": "ok"})

# Create your views here.
