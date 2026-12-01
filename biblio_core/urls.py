from django.contrib import admin
from django.urls import path
from catalogo.views import inicio_gimnasio, lista_afiliados

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio_gimnasio),
    path('api/afiliados/', lista_afiliados),
]