from django.contrib import admin
from .models import Directeur, Etudiant, Professeur, Programme


admin.site.register(Directeur)
admin.site.register(Programme)
admin.site.register(Etudiant)
admin.site.register(Professeur)


# Register your models here.
