from django.urls import include, path
from . import views

app_name = 'musicas'

urlpatterns = [
    path('', views.home, name='home'),
    path('lista/', views.lista, name='lista'),
    path('detalhe/', views.detalhe, name='detalhe'),
]