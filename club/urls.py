from django.urls import path
from . import views

urlpatterns = [
    # ======================
    # PAGES PRINCIPALES
    # ======================
    path('', views.accueil, name='accueil'),
    path('inscription/', views.inscription, name='inscription'),
    path('utilisateurs/', views.liste_utilisateurs, name='utilisateurs'),

    # ======================
    # AUTH
    # ======================
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ======================
    # DASHBOARD COACH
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
    # COMMENTAIRES (IMPORTANT)
    # ======================
    path(
        'commentaire/<int:notif_id>/',
        views.ajouter_commentaire,
        name='commentaire'
    ),
]