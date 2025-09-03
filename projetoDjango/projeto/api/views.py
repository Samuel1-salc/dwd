
from rest_framework import generics
from .models import Aluno, Treino, Workout
from .serializer import AlunoSerializer, TreinoSerializer, WorkoutSerializer
# Endpoint para listar todos os exercícios (Workout)
from rest_framework import generics

class WorkoutListView(generics.ListAPIView):
	queryset = Workout.objects.all()
	serializer_class = WorkoutSerializer

# View para listar e criar alunos
class AlunoListCreateView(generics.ListCreateAPIView):
	queryset = Aluno.objects.all()
	serializer_class = AlunoSerializer

# View para listar e criar treinos
class TreinoListCreateView(generics.ListCreateAPIView):
	queryset = Treino.objects.all()
	serializer_class = TreinoSerializer
