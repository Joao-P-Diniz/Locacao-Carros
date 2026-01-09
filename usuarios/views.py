from django.shortcuts import render, redirect
from .models import Usuario
from django.contrib.auth.hashers import make_password, check_password
from carros.models import Carro
from locacoes.models import Locacao

def cadastro(request):

    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        confirmar_senha = request.POST.get('confirmar_senha')
        perfil = request.POST.get('perfil')

        # Validação básica
        if senha != confirmar_senha:
            return render(request, 'usuario/cadastro.html', {
                'erro': 'As senhas não coincidem'
            })

        # Verificar se email já existe
        if Usuario.objects.filter(email=email).exists():
            return render(request, 'usuario/cadastro.html', {
                'erro': 'Email já cadastrado'
            })

        # Criar usuário
        Usuario.objects.create(
            nome=nome,
            email=email,
            senha=make_password(senha),
            perfil=perfil
        )

        return redirect('login')

    return render(request, 'usuario/cadastro.html')

def login_view(request):

    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        try:
            usuario = Usuario.objects.get(email=email)
        except Usuario.DoesNotExist:
            return render(request, 'usuario/login.html', {
                'erro': 'Email ou senha inválidos'
            })

        if not check_password(senha, usuario.senha):
            return render(request, 'usuario/login.html', {
                'erro': 'Email ou senha inválidos'
            })

        if not usuario.ativo:
            return render(request, 'usuario/login.html', {
                'erro': 'Usuário desativado'
            })

        # 🔐 CRIAR SESSÃO MANUAL
        request.session['usuario_id'] = usuario.id
        request.session['usuario_nome'] = usuario.nome
        request.session['perfil'] = usuario.perfil

        # Redirecionamento inicial
        return redirect('dashboard')

    return render(request, 'usuario/login.html')

def dashboard(request):

    if not request.session.get('usuario_id'):
        return redirect('login')

    perfil = request.session.get('perfil')

    context = {
        'perfil': perfil
    }

    # 🔢 DADOS GERAIS
    if perfil in ['FUNCIONARIO', 'ADMIN']:
        context['total_carros'] = Carro.objects.count()
        context['carros_disponiveis'] = Carro.objects.filter(disponivel=True).count()
        context['locacoes_ativas'] = Locacao.objects.filter(ativa=True).count()

    # 👤 DADOS DO CLIENTE
    if perfil == 'CLIENTE':
        context['minhas_locacoes'] = Locacao.objects.filter(
            usuario_id=request.session['usuario_id']
        ).count()

    return render(request, 'dashboard.html', context)

def logout_view(request):
    request.session.flush()
    return redirect('login')
