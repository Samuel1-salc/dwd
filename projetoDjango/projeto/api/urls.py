from django.urls import path
from .views import AlunoListCreateView, TreinoListCreateView, WorkoutListView

urlpatterns = [
	path('alunos/', AlunoListCreateView.as_view(), name='aluno-list-create'),
	path('treinos/', TreinoListCreateView.as_view(), name='treino-list-create'),
	path('workouts/', WorkoutListView.as_view(), name='workout-list'),
]
