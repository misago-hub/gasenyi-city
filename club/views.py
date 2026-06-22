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
# 🔐 HELPERS
# ======================
def login_required(request):
    return request.session.get('user_id') is not None


def coach_required(request):
    return request.session.get('role') == 'coach'


# ======================
# ACCUEIL
# ======================
def accueil(request):
    notifications = Notification.objects.all().order_by('-id')
    membres = Utilisateur.objects.all()

    return render(request, 'accueil.html', {
        'notifications': notifications,
        'membres': membres,
        'user_id': request.session.get('user_id')
    })


# ======================
# INSCRIPTION (FIXÉ)
# ======================
def inscription(request):
    if request.method == "POST":
        form = UtilisateurForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)

            password = form.cleaned_data.get('password')
            if password:
                user.set_password(password)

            user.save()
            return redirect('login')
    else:
        form = UtilisateurForm()

    return render(request, 'inscription.html', {'form': form})


# ======================
# UTILISATEURS
# ======================
def liste_utilisateurs(request):
    if not login_required(request):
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
# PRESENCE
# ======================
def presence_present(request, user_id):
    if not login_required(request):
        return redirect('login')

    user = get_object_or_404(Utilisateur, id=user_id)

    Presence.objects.create(
        utilisateur=user,
        statut='present',
        date=timezone.now()
    )

    return redirect('utilisateurs')


def presence_absent(request, user_id):
    if not login_required(request):
        return redirect('login')

    user = get_object_or_404(Utilisateur, id=user_id)

    Presence.objects.create(
        utilisateur=user,
        statut='absent',
        date=timezone.now()
    )

    return redirect('utilisateurs')


# ======================
# DASHBOARD
# ======================
def dashboard(request):
    if not login_required(request):
        return redirect('login')

    if not coach_required(request):
        return redirect('accueil')

    utilisateurs = Utilisateur.objects.all()
    presences = Presence.objects.all().order_by('-id')
    notifications = Notification.objects.all().order_by('-id')

    return render(request, 'dashboard.html', {
        'utilisateurs': utilisateurs,
        'presences': presences,
        'notifications': notifications,
    })


# ======================
# VOIR NOTIFICATION
# ======================
def voir_notification(request, notif_id, user_id):
    if not login_required(request):
        return redirect('login')

    notification = get_object_or_404(Notification, id=notif_id)
    user = get_object_or_404(Utilisateur, id=user_id)

    lecture, created = LectureNotification.objects.get_or_create(
        notification=notification,
        utilisateur=user
    )

    lecture.vu = True
    lecture.date_lecture = timezone.now()
    lecture.save()

    return redirect('accueil')


# ======================
# LOGIN (FIXÉ)
# ======================
def login_view(request):
    if request.method == "POST":
        nom = request.POST.get('username')
        password = request.POST.get('password')

        user = Utilisateur.objects.filter(nom__iexact=nom.strip()).first()

        if not user:
            return render(request, 'login.html', {
                'error': 'Utilisateur introuvable'
            })

        if not user.check_password(password):
            return render(request, 'login.html', {
                'error': 'Mot de passe incorrect'
            })

        request.session['user_id'] = user.id
        request.session['role'] = user.role

        if user.role == "coach":
            return redirect('dashboard')
        else:
            return redirect('accueil')

    return render(request, 'login.html')


# ======================
# LOGOUT
# ======================
def logout_view(request):
    request.session.flush()
    return redirect('login')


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