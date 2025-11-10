from django.shortcuts import render
from django.views import generic
from django.views.generic.base import TemplateView


def index(request):
    return render(request, 'seisaku/index.html')
# Create your views here.

class TopView(TemplateView):
    template_name = 'seisaku/index.html'
