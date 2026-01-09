from django.urls import path
from .views import carros_disponiveis, alugar_carro, minhas_locacoes,devolver_carro

urlpatterns = [
    path('carros/disponiveis/', carros_disponiveis, name='carros_disponiveis'),
    path('alugar/<int:carro_id>/', alugar_carro, name='alugar_carro'),
    path('minhas-locacoes/', minhas_locacoes, name='minhas_locacoes'),
    path('devolver/<int:locacao_id>/', devolver_carro, name='devolver_carro'),
]
