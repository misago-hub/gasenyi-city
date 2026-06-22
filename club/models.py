print("MODELS CHARGÉ OK")

from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password


# ======================
# UTILISATEUR
# ======================
class Utilisateur(models.Model):
    ROLE_CHOICES = [
        ('coach', 'Coach'),
        ('joueur', 'Joueur'),
        ('fan', 'Fan'),
    ]

    nom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    password = models.CharField(max_length=255)

    # 🔥 AJOUT IMPORTANT (SANS CHANGER TON SYSTEME)
    is_validated = models.BooleanField(default=False)   # validation admin
    is_suspended = models.BooleanField(default=False)   # blocage admin

    date_creation = models.DateTimeField(default=timezone.now)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return f"{self.nom} ({self.role})"


# ======================
# NOTIFICATION (FULL MEDIA)
# ======================
class Notification(models.Model):
    titre = models.CharField(max_length=255)
    message = models.TextField()

    image = models.ImageField(upload_to='images/', blank=True, null=True)
    document = models.FileField(upload_to='documents/', blank=True, null=True)
    audio = models.FileField(upload_to='audio/', blank=True, null=True)
    video = models.FileField(upload_to='video/', blank=True, null=True)

    date_envoi = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.titre


# ======================
# PRESENCE
# ======================
class Presence(models.Model):
    STATUT_CHOICES = [
        ('present', 'Présent'),
        ('absent', 'Absent'),
    ]

    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE)
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES)
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.utilisateur.nom} - {self.statut}"


# ======================
# LECTURE NOTIFICATION
# ======================
class LectureNotification(models.Model):
    notification = models.ForeignKey(Notification, on_delete=models.CASCADE)
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE)

    vu = models.BooleanField(default=False)
    date_lecture = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.utilisateur.nom} a lu {self.notification.titre}"


# ======================
# COMMENTAIRE
# ======================
class Commentaire(models.Model):
    notification = models.ForeignKey(Notification, on_delete=models.CASCADE)
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE)

    texte = models.TextField()
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.utilisateur.nom} - commentaire"