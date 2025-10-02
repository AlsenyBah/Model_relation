from django.urls import path
from . import views

urlpatterns = [
    # --- Programmes ---
    path('programmes/', views.programme_list, name='programme-list'),
    path('programmes/<int:pk>/', views.programme_detail, name='programme-detail'),

    # --- Étudiants ---
    path('etudiants/', views.etudiant_list, name='etudiant-list'),
    path('etudiants/<int:pk>/', views.etudiant_detail, name='etudiant-detail'),

    # --- Professeurs ---
    path('professeurs/', views.professeur_list, name='professeur-list'),
    path('professeurs/<int:pk>/', views.professeur_detail, name='professeur-detail'),

    # --- Page d'accueil ---
    path('', views.index, name='index'),
]
