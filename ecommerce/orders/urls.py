from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_history, name='orders'),
    path('checkout/', views.checkout, name='checkout'),
    path('history/', views.order_history, name='order_history'),
]