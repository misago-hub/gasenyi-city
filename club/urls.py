from django.urls import path
from . import views

urlpatterns = [
    # ======================
    # PAGES PRINCIPALES
    # ======================
    path('', views.accueil, name='accueil'),

    path('inscription/', views.inscription, name='inscription'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ======================
    # UTILISATEURS
    # ======================
    path('utilisateurs/', views.liste_utilisateurs, name='utilisateurs'),

    # ======================
    # DASHBOARD
    # ======================
    path('dashboard/', views.dashboard, name='dashboard'),

    # ======================
    # PRESENCE
    # ======================
    path('presence/<int:user_id>/', views.presence_present, name='presence'),
    path('absence/<int:user_id>/', views.presence_absent, name='absence'),

    # ======================
    # NOTIFICATIONS
    # ======================
    path(
        'notification/<int:notif_id>/<int:user_id>/',
        views.voir_notification,
        name='voir_notification'
    ),

    # ======================
    # COMMENTAIRES
    # ======================
    path(
        'commentaire/<int:notif_id>/',
        views.ajouter_commentaire,
        name='commentaire'
    ),

    # ======================
    # 🆕 ADMIN CUSTOM (VALIDATION UTILISATEURS)
    # ======================
    path(
        'admin-utilisateurs-attente/',
        views.utilisateurs_attente,
        name='utilisateurs_attente'
    ),

    path(
        'valider-utilisateur/<int:user_id>/',
        views.valider_utilisateur,
        name='valider_utilisateur'
    ),

    path(
        'suspendre-utilisateur/<int:user_id>/',
        views.suspendre_utilisateur,
        name='suspendre_utilisateur'
    ),
]