from rest_framework import serializers

from .models import Aluno, Treino, Workout
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
	class Meta:
		model = User
		fields = ['id', 'username', 'email']

class AlunoSerializer(serializers.ModelSerializer):
	user = UserSerializer()

	class Meta:
		model = Aluno
		fields = '__all__'


class WorkoutSerializer(serializers.ModelSerializer):
	class Meta:
		model = Workout
		fields = '__all__'

class TreinoSerializer(serializers.ModelSerializer):
	class Meta:
		model = Treino
		fields = '__all__'