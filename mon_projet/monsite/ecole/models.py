# from django.db import models
# from django.contrib.auth.models import User

# # OneToOne : Directeur lié à un seul utilisateur
# class Directeur(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     bureau = models.CharField(max_length=50)

#     def __str__(self):
#         return f"Directeur {self.user.username}"

# # ForeignKey : Étudiant inscrit dans un seul cours
# class Cours(models.Model):
#     titre = models.CharField(max_length=100)

#     def __str__(self):
#         return self.titre

# class Etudiant(models.Model):
#     nom = models.CharField(max_length=100)
#     cours = models.ForeignKey(Cours, on_delete=models.CASCADE)

#     def __str__(self):
#         return self.nom

# # ManyToMany : Professeur enseigne plusieurs cours
# class Professeur(models.Model):
#     nom = models.CharField(max_length=100)
#     cours = models.ManyToManyField(Cours)

#     def __str__(self):
#         return self.nom

# Create your models here.



from django.db import models
from django.contrib.auth.models import User

# OneToOne : Directeur lié à un seul utilisateur
class Directeur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bureau = models.CharField(max_length=50)

    def __str__(self):
        return f"Directeur {self.user.username}"

# ForeignKey : Étudiant inscrit dans un seul programme
class Programme(models.Model):
    titre = models.CharField(max_length=100)

    def __str__(self):
        return self.titre

class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    programme = models.ForeignKey(Programme, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom

# ManyToMany : Professeur enseigne dans plusieurs programmes
class Professeur(models.Model):
    nom = models.CharField(max_length=100)
    programmes = models.ManyToManyField(Programme)

    def __str__(self):
        return self.nom
