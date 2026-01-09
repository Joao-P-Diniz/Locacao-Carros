from django.urls import path
from .views import cadastrar_carro, listar_carros

urlpatterns = [
    path('carros/cadastrar/', cadastrar_carro, name='cadastrar_carro'),
    path('carros/', listar_carros, name='listar_carros'),
]
