
from django.db import models
from django.contrib.auth.models import User

# Create your models here.



class Aluno(models.Model):
    username      = models.CharField(max_length=100)
    cpf           = models.CharField(max_length=14, unique=True)
    unidade       = models.CharField(max_length=100)
    plano         = models.CharField(max_length=50)
    data_inicio   = models.DateField()
    data_termino  = models.DateField(null=True, blank=True)
    phone         = models.CharField(max_length=15)
    typeUser      = models.CharField(max_length=20)


    def __str__(self):
        return f"{self.user.username} - {self.plano}"



class Treino(models.Model):
    instrutor       = models.ForeignKey("Personal", on_delete=models.CASCADE, related_name="treinos")
    aluno           = models.ForeignKey("Aluno", on_delete=models.CASCADE, related_name="treinos")
    id_treino_criado = models.IntegerField()  # pode virar UUID depois
    letra_treino    = models.CharField(max_length=5)
    num_exercicio   = models.IntegerField()
    nome_exercicio  = models.CharField(max_length=100)
    series          = models.IntegerField()
    repeticoes      = models.CharField(max_length=20)
    observacao      = models.TextField(blank=True, null=True)
    data_criacao    = models.DateField(auto_now_add=True)


    def __str__(self):
        return f"Treino {self.letra_treino} - {self.aluno.username}"


class Workout(models.Model):
    nome_exercicio = models.CharField(max_length=100)
    grupo_muscular = models.CharField(max_length=100)
    descricao      = models.TextField(blank=True, null=True)
    imagem = models.URLField(blank=True, null=True)


    def __str__(self):
        return f"{self.nome_exercicio} - {self.grupo_muscular}"


class Personal(models.Model):
    username     = models.CharField(max_length=100)
    email        = models.EmailField(unique=True)
    cpf          = models.CharField(max_length=14, unique=True)
    unidade      = models.CharField(max_length=100)
    servico      = models.CharField(max_length=100)
    data_entrada = models.DateField()
    data_saida   = models.DateField(null=True, blank=True)
    phone        = models.CharField(max_length=15)
    typeUser     = models.CharField(max_length=20, default="instrutor")


    def __str__(self):
        return f"{self.username} - {self.servico}"
