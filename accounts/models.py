from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):  # <--- O NOME TEM QUE SER EXATAMENTE "Usuario"
    nome_completo = models.CharField(max_length=255)
    registro_profissional = models.CharField('CRP/Registro', max_length=50, blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    
    def __str__(self):
        return self.username