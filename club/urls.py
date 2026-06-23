from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),

    path('inscription/', views.inscription, name='inscription'),

    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('utilisateurs/', views.liste_utilisateurs, name='utilisateurs'),

    path('utilisateurs-attente/', views.utilisateurs_attente, name='utilisateurs_attente'),

    path('valider-utilisateur/<int:user_id>/', views.valider_utilisateur, name='valider_utilisateur'),
    path('suspendre-utilisateur/<int:user_id>/', views.suspendre_utilisateur, name='suspendre_utilisateur'),

    path('presence-present/<int:user_id>/', views.presence_present, name='presence_present'),
    path('presence-absent/<int:user_id>/', views.presence_absent, name='presence_absent'),

    path(
        'commentaire/<int:notif_id>/',
        views.ajouter_commentaire,
        name='ajouter_commentaire'
    ),
]