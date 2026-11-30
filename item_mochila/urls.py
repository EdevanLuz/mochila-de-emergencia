from django.urls import path
from . import views

app_name = 'item_mochila'

urlpatterns = [
    path('', views.ItemListView.as_view(), name='item_list'),
    path('novo/', views.ItemCreateView.as_view(), name='item_create'),
]
