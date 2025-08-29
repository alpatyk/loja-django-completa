from django.contrib import admin
from .models import Categoria, Produto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug']
    prepopulated_fields = {'slug': ('nome',)}

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug', 'preco', 'disponivel', 'data_criacao']
    list_filter = ['disponivel', 'data_criacao', 'categoria']
    list_editable = ['preco', 'disponivel']
    prepopulated_fields = {'slug': ('nome',)}