# seisaku/urls.py
from django.urls import path
from . import views
from seisaku.views import TopView


app_mane='seisaku'
urlpatterns = [
    path('', views.TopView.as_view(), name='top'),
]