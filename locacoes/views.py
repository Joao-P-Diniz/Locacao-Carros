from django.shortcuts import render, redirect, get_object_or_404
from datetime import date
from .models import Locacao
from carros.models import Carro
from usuarios.models import Usuario

def carros_disponiveis(request):

    # 🔐 proteção
    if not request.session.get('usuario_id'):
        return redirect('login')

    if request.session.get('perfil') != 'CLIENTE':
        return redirect('dashboard')

    carros = Carro.objects.filter(disponivel=True)
    return render(request, 'locacoes/carros_disponiveis.html', {
        'carros': carros
    })

def alugar_carro(request, carro_id):

    if not request.session.get('usuario_id'):
        return redirect('login')

    if request.session.get('perfil') != 'CLIENTE':
        return redirect('dashboard')

    carro = Carro.objects.get(id=carro_id)
    usuario = Usuario.objects.get(id=request.session['usuario_id'])

    # Exemplo fixo: 3 dias (na próxima aula vira formulário)
    dias = 3
    valor_total = dias * carro.valor_diaria

    Locacao.objects.create(
        usuario=usuario,
        carro=carro,
        data_fim=date.today(),
        dias=dias,
        valor_total=valor_total
    )

    carro.disponivel = False
    carro.save()

    return redirect('minhas_locacoes')

def minhas_locacoes(request):

    if not request.session.get('usuario_id'):
        return redirect('login')

    locacoes = Locacao.objects.filter(
        usuario_id=request.session['usuario_id']
    )

    return render(request, 'locacoes/minhas_locacoes.html', {
        'locacoes': locacoes
    })

def devolver_carro(request, locacao_id):

    # 🔐 proteção
    if not request.session.get('usuario_id'):
        return redirect('login')

    if request.session.get('perfil') != 'CLIENTE':
        return redirect('dashboard')

    locacao = get_object_or_404(Locacao, id=locacao_id)

    # garante que a locação pertence ao usuário logado
    if locacao.usuario_id != request.session['usuario_id']:
        return redirect('minhas_locacoes')

    if locacao.ativa:
        locacao.ativa = False
        locacao.save()

        carro = locacao.carro
        carro.disponivel = True
        carro.save()

    return redirect('minhas_locacoes')
