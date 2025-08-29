from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from paginas import views as paginas_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', paginas_views.home, name='home'),
    path('sobre/', paginas_views.sobre, name='sobre'),
    path('produtos/', include('produtos.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns = [
    path('admin/', admin.site.urls),
]
