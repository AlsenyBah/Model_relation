from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Etudiant, Professeur, Programme
from .serializers import EtudiantSerializer, ProgrammeSerializer, ProfesseurSerializer
from django.shortcuts import render


# ==============================
# CRUD PROGRAMMES
# ==============================

# Liste des programmes OU création d’un programme
@api_view(['GET', 'POST'])
def programme_list(request):
    if request.method == 'GET':
        # On récupère tous les programmes en base
        programmes = Programme.objects.all()
        serializer = ProgrammeSerializer(programmes, many=True)  # Conversion en JSON
        return Response(serializer.data)

    elif request.method == 'POST':
        # On crée un nouveau programme avec les données envoyées
        serializer = ProgrammeSerializer(data=request.data)
        if serializer.is_valid():  # Validation des données
            serializer.save()  # Sauvegarde en base
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Récupérer, modifier ou supprimer un programme spécifique
@api_view(['GET', 'PUT', 'DELETE'])
def programme_detail(request, pk):
    # On cherche le programme correspondant à l’ID (pk)
    programme = get_object_or_404(Programme, pk=pk)

    if request.method == 'GET':
        # On retourne les infos du programme
        serializer = ProgrammeSerializer(programme)
        return Response(serializer.data)

    elif request.method == 'PUT':
        # On met à jour un programme avec de nouvelles données
        serializer = ProgrammeSerializer(programme, data=request.data)
        if serializer.is_valid():
            serializer.save()  # Sauvegarde les modifications
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        # On supprime le programme
        programme.delete()
        return Response({"message": "Programme supprimé avec succès"}, status=status.HTTP_204_NO_CONTENT)


# ==============================
# CRUD ETUDIANTS
# ==============================

# Liste des étudiants OU création d’un étudiant
@api_view(['GET', 'POST'])
def etudiant_list(request):
    if request.method == 'GET':
        etudiants = Etudiant.objects.all()
        serializer = EtudiantSerializer(etudiants, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = EtudiantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Récupérer, modifier ou supprimer un étudiant
@api_view(['GET', 'PUT', 'DELETE'])
def etudiant_detail(request, pk):
    etudiant = get_object_or_404(Etudiant, pk=pk)

    if request.method == 'GET':
        serializer = EtudiantSerializer(etudiant)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = EtudiantSerializer(etudiant, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        etudiant.delete()
        return Response({"message": "Étudiant supprimé avec succès"}, status=status.HTTP_204_NO_CONTENT)


# ==============================
# CRUD PROFESSEURS
# ==============================

# Liste des professeurs OU création d’un professeur
@api_view(['GET', 'POST'])
def professeur_list(request):
    if request.method == 'GET':
        professeurs = Professeur.objects.all()
        serializer = ProfesseurSerializer(professeurs, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ProfesseurSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Récupérer, modifier ou supprimer un professeur
@api_view(['GET', 'PUT', 'DELETE'])
def professeur_detail(request, pk):
    professeur = get_object_or_404(Professeur, pk=pk)

    if request.method == 'GET':
        serializer = ProfesseurSerializer(professeur)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = ProfesseurSerializer(professeur, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        professeur.delete()
        return Response({"message": "Professeur supprimé avec succès"}, status=status.HTTP_204_NO_CONTENT)
    

    from django.shortcuts import render

def index(request):
    return render(request, "ecole/index.html")

