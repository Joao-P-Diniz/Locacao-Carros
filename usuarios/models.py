from django.db import models

class Usuario(models.Model):

    PERFIS = (
        ('CLIENTE', 'Cliente'),
        ('FUNCIONARIO', 'Funcionário'),
        ('ADMIN', 'Administrador'),
    )

    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=255)
    perfil = models.CharField(max_length=20, choices=PERFIS, default='CLIENTE')
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome
