from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('sell/', views.record_sale, name='record_sale'),
    path('edit/<int:pk>/', views.update_product, name='update_product'),
    path('restock/<int:pk>/', views.restock_product, name='restock_product'),
    path('delete/<int:pk>/', views.delete_product, name='delete_product'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='inventory/login.html'), name='login'),
    path('logout/', auth_views.LoginView.as_view(), name='logout'),
]