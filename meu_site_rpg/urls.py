# meu_site_rpg/urls.py

from django.contrib import admin
from django.urls import path, include
from core import views  # Isto já deve estar aqui

urlpatterns = [
    path('', views.pagina_inicial, name='home'),

    # Eu tinha mudado o nome disto para 'ranks/' na minha sugestão,
    # mas vamos manter o seu original 'sistema/' para evitar confusão.
    path('sistema/', views.pagina_do_sistema, name='sistema'), 
    
    # 👇 ESTA É A LINHA QUE FALTAVA 👇
    path('atributos/', views.pagina_atributos, name='atributos'),

    # Rotas do Admin e Login
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), 
]

urlpatterns = [
    path('', views.pagina_inicial, name='home'),
    path('sistema/', views.pagina_do_sistema, name='sistema'), 
    path('atributos/', views.pagina_atributos, name='atributos'),

    # 👇 ADICIONE ESTA NOVA LINHA 👇
    path('seres/', views.pagina_seres, name='seres'),

    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), 
]

urlpatterns = [
    path('', views.pagina_inicial, name='home'),
    path('sistema/', views.pagina_do_sistema, name='sistema'), 
    path('atributos/', views.pagina_atributos, name='atributos'),
    path('seres/', views.pagina_seres, name='seres'),

    # 👇 ADICIONE ESTA NOVA LINHA 👇
    path('xp/', views.pagina_xp, name='xp'),

    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), 
]