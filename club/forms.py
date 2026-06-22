from django import forms
from .models import Utilisateur


class UtilisateurForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mot de passe'
        })
    )

    class Meta:
        model = Utilisateur
        fields = ['nom', 'telephone', 'email', 'role', 'password']

        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom complet'
            }),
            'telephone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Téléphone'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email'
            }),
            'role': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

        labels = {
            'nom': 'Nom complet',
            'telephone': 'Téléphone',
            'email': 'Adresse email',
            'role': 'Rôle',
            'password': 'Mot de passe',
        }

    # 🔥 IMPORTANT: sécurité du password
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user