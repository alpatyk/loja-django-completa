from django.urls import path
from . import views

app_name = 'produtos'

urlpatterns = [
    path('', views.lista_produtos, name='lista_produtos'),
    path('<slug:categoria_slug>/', views.lista_produtos, name='lista_produtos_por_categoria'),
    path('<int:id>/<slug:slug>/', views.detalhe_produto, name='detalhe_produto'),
]