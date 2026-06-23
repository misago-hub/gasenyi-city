from django.contrib import admin
from .models import Utilisateur, Notification, Presence, LectureNotification, Commentaire


# =========================
# NOTIFICATION
# =========================
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('titre', 'date_envoi')

    fieldsets = (
        ('Contenu principal', {
            'fields': ('titre', 'message')
        }),
        ('Fichiers médias', {
            'fields': ('image', 'document', 'audio', 'video')
        }),
    )


# =========================
# UTILISATEURS (AMÉLIORÉ)
# =========================
@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):

    list_display = (
        'nom',
        'email',
        'telephone',
        'role',
        'is_validated',
        'is_suspended'
    )

    list_filter = (
        'role',
        'is_validated',
        'is_suspended'
    )

    search_fields = (
        'nom',
        'email',
        'telephone'
    )

    actions = ['valider_utilisateurs', 'suspendre_utilisateurs']

    def valider_utilisateurs(self, request, queryset):
        queryset.update(is_validated=True, is_suspended=False)
    valider_utilisateurs.short_description = "✔ Valider utilisateurs sélectionnés"

    def suspendre_utilisateurs(self, request, queryset):
        queryset.update(is_suspended=True, is_validated=False)
    suspendre_utilisateurs.short_description = "❌ Suspendre utilisateurs sélectionnés"


# =========================
# PRESENCE
# =========================
@admin.register(Presence)
class PresenceAdmin(admin.ModelAdmin):
    list_display = ('utilisateur', 'statut', 'date')


# =========================
# LECTURE NOTIFICATION
# =========================
@admin.register(LectureNotification)
class LectureNotificationAdmin(admin.ModelAdmin):
    list_display = ('notification', 'utilisateur', 'vu', 'date_lecture')


# =========================
# COMMENTAIRES
# =========================
@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    list_display = ('notification', 'utilisateur', 'date')