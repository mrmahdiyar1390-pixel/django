from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('products/', views.all_products, name='products'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('product/<int:product_id>/save/', views.save_order, name='save_order'),
    path('search/', views.search, name='search'),
    path('rules/', views.rules, name='rules'),
    path('questions/', views.questions, name='qu'),
    path('login/', views.login, name='log'),
    path('Home-en', views.index_en, name='indexen'),
    path('products-en/', views.all_products_en, name='productsen'),
    path('product-en/<int:product_id>/', views.product_detail_en, name='product_detailen'),
    path('product-en/<int:product_id>/save/', views.save_order_en, name='save_orderen'),
    path('search-en/', views.search_en, name='searchen'),
    path('rules-en/', views.rules_en, name='rulesen'),
    path('questions-en/', views.questions_en, name='quen'),
    path('login-en/', views.login_en, name='logen'),
]
