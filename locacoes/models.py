from django.db import models
from usuarios.models import Usuario
from carros.models import Carro

class Locacao(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    carro = models.ForeignKey(Carro, on_delete=models.CASCADE)

    data_inicio = models.DateField(auto_now_add=True)
    data_fim = models.DateField()
    dias = models.IntegerField()
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)

    ativa = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.usuario.nome} - {self.carro.modelo}"
