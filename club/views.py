from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .models import (
    Utilisateur,
    Notification,
    Presence,
    LectureNotification,
    Commentaire
)

from .forms import UtilisateurForm


# ======================
# ACCUEIL
# ======================
def accueil(request):
    notifications = Notification.objects.all().order_by('-id')
    membres = Utilisateur.objects.filter(is_validated=True)

    return render(request, 'accueil.html', {
        'notifications': notifications,
        'membres': membres,
        'user_id': request.session.get('user_id')
    })


# ======================
# INSCRIPTION
# ======================
def inscription(request):
    if request.method == "POST":
        form = UtilisateurForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.is_validated = False
            user.is_suspended = False
            user.save()

            return render(request, 'inscription.html', {
                'form': UtilisateurForm(),
                'success': "Inscription réussie. En attente de validation."
            })

    else:
        form = UtilisateurForm()

    return render(request, 'inscription.html', {'form': form})


# ======================
# LOGIN
# ======================
def login_view(request):
    if request.method == "POST":
        nom = request.POST.get('username')
        password = request.POST.get('password')

        user = Utilisateur.objects.filter(nom__iexact=nom.strip()).first()

        if not user:
            return render(request, 'login.html', {'error': 'Utilisateur introuvable'})

        if user.is_suspended:
            return render(request, 'login.html', {'error': 'Compte suspendu'})

        if not user.is_validated:
            return render(request, 'login.html', {'error': 'Compte en attente de validation'})

        if not user.check_password(password):
            return render(request, 'login.html', {'error': 'Mot de passe incorrect'})

        request.session['user_id'] = user.id
        request.session['role'] = user.role

        if user.role == "coach":
            return redirect('dashboard')

        return redirect('accueil')

    return render(request, 'login.html')


# ======================
# LOGOUT
# ======================
def logout_view(request):
    request.session.flush()
    return redirect('login')


# ======================
# LISTE UTILISATEURS
# ======================
def liste_utilisateurs(request):
    if not request.session.get('user_id'):
        return redirect('login')

    joueurs = Utilisateur.objects.filter(role='joueur')
    fans = Utilisateur.objects.filter(role='fan')
    coachs = Utilisateur.objects.filter(role='coach')

    return render(request, 'utilisateurs.html', {
        'joueurs': joueurs,
        'fans': fans,
        'coachs': coachs,
    })


# ======================
# DASHBOARD COACH (CORRIGÉ)
# ======================
def dashboard(request):
    if not request.session.get('user_id'):
        return redirect('login')

    if request.session.get('role') != 'coach':
        return redirect('accueil')

    users_attente = Utilisateur.objects.filter(
        is_validated=False,
        is_suspended=False
    )

    utilisateurs = Utilisateur.objects.all()

    return render(request, 'dashboard.html', {
        'users_attente': users_attente,
        'utilisateurs': utilisateurs,
        'total_attente': users_attente.count()
    })


# ======================
# PRESENCE
# ======================
def presence_present(request, user_id):
    user = get_object_or_404(Utilisateur, id=user_id)

    Presence.objects.create(
        utilisateur=user,
        statut='present',
        date=timezone.now()
    )

    return redirect('utilisateurs')


def presence_absent(request, user_id):
    user = get_object_or_404(Utilisateur, id=user_id)

    Presence.objects.create(
        utilisateur=user,
        statut='absent',
        date=timezone.now()
    )

    return redirect('utilisateurs')


# ======================
# NOTIFICATIONS
# ======================
def voir_notification(request, notif_id, user_id):
    notification = get_object_or_404(Notification, id=notif_id)
    user = get_object_or_404(Utilisateur, id=user_id)

    LectureNotification.objects.get_or_create(
        notification=notification,
        utilisateur=user
    )

    return redirect('accueil')


# ======================
# COMMENTAIRES
# ======================
def ajouter_commentaire(request, notif_id):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = get_object_or_404(Utilisateur, id=user_id)
    notification = get_object_or_404(Notification, id=notif_id)

    if request.method == "POST":
        texte = request.POST.get('texte')

        if texte:
            Commentaire.objects.create(
                notification=notification,
                utilisateur=user,
                texte=texte
            )

    return redirect('accueil')


# ======================
# UTILISATEURS EN ATTENTE (COACH)
# ======================
def utilisateurs_attente(request):
    if not request.session.get('user_id'):
        return redirect('login')

    if request.session.get('role') != 'coach':
        return redirect('accueil')

    users = Utilisateur.objects.filter(
        is_validated=False,
        is_suspended=False
    )

    return render(request, 'utilisateurs_attente.html', {
        'users': users
    })


# ======================
# VALIDATION
# ======================
def valider_utilisateur(request, user_id):
    user = get_object_or_404(Utilisateur, id=user_id)
    user.is_validated = True
    user.is_suspended = False
    user.save()

    return redirect('utilisateurs_attente')


# ======================
# SUSPENSION
# ======================
def suspendre_utilisateur(request, user_id):
    user = get_object_or_404(Utilisateur, id=user_id)
    user.is_suspended = True
    user.is_validated = False
    user.save()

    return redirect('utilisateurs_attente')