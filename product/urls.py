from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name = 'home'),
    path('create/',views.product_create,name='product')
    ]