from django.urls import path
from . import views

urlpatterns = [
    path('passado/', views.dashboard_passado, name='dashboard_passado'),
    path('passado/nova-epoca/', views.criar_epoca, name='criar_epoca'),
    path('passado/epoca/<int:epoca_id>/', views.detalhe_epoca, name='detalhe_epoca'),
    path('futuro/', views.dashboard_futuro, name='dashboard_futuro'),
    path('futuro/definir/', views.criar_visao, name='criar_visao'),
    path('presente/', views.dashboard_presente, name='dashboard_presente'),



]