from django.shortcuts import render, redirect
from .models import Carro

def cadastrar_carro(request):

    # 🔐 proteção
    if not request.session.get('usuario_id'):
        return redirect('login')

    if request.session.get('perfil') != 'FUNCIONARIO':
        return redirect('dashboard')

    if request.method == 'POST':
        marca = request.POST.get('marca')
        modelo = request.POST.get('modelo')
        ano = request.POST.get('ano')
        valor_diaria = request.POST.get('valor_diaria')

        Carro.objects.create(
            marca=marca,
            modelo=modelo,
            ano=ano,
            valor_diaria=valor_diaria
        )

        return redirect('listar_carros')

    return render(request, 'carros/cadastro.html')

def listar_carros(request):

    if not request.session.get('usuario_id'):
        return redirect('login')

    carros = Carro.objects.all()
    return render(request, 'carros/listar.html', {'carros': carros})
