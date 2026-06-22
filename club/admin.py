from django.contrib import admin
from .models import Utilisateur, Notification, Presence, LectureNotification, Commentaire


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


@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ('nom', 'role', 'email', 'telephone')


@admin.register(Presence)
class PresenceAdmin(admin.ModelAdmin):
    list_display = ('utilisateur', 'statut', 'date')


@admin.register(LectureNotification)
class LectureNotificationAdmin(admin.ModelAdmin):
    list_display = ('notification', 'utilisateur', 'vu', 'date_lecture')


@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    list_display = ('notification', 'utilisateur', 'date')