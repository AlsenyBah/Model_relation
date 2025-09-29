from rest_framework import serializers
from .models import Etudiant, Professeur, Programme

class ProgrammeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Programme
        fields = ['id', 'titre']  # les champs qu’on veut exposer en JSON



class EtudiantSerializer(serializers.ModelSerializer):
    # Affiche aussi le titre du programme
    programme_nom = serializers.CharField(source='programme.titre', read_only=True)

    class Meta:
        model = Etudiant
        fields = ['id', 'nom', 'programme', 'programme_nom']

class ProfesseurSerializer(serializers.ModelSerializer):
    programmes = ProgrammeSerializer(many=True, read_only=True)  # affiche les programmes liés
    programme_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Programme.objects.all(), source="programmes"
    )  # permet d’ajouter des programmes via leurs IDs

    class Meta:
        model = Professeur
        fields = ['id', 'nom', 'programmes', 'programme_ids']

