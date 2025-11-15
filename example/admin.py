from django.contrib import admin
from .models import Participant


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    """Configuration de l'interface d'administration pour le modèle Participant"""

    # Colonnes affichées dans la liste
    list_display = ('nom_complet', 'email', 'entreprise', 'poste', 'date_inscription', 'actif')

    # Filtres disponibles dans la barre latérale
    list_filter = ('actif', 'date_inscription', 'entreprise')

    # Champs de recherche
    search_fields = ('nom', 'prenom', 'email', 'entreprise', 'telephone')

    # Champs en lecture seule
    readonly_fields = ('date_inscription',)

    # Organisation des champs dans le formulaire
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('nom', 'prenom', 'email', 'telephone')
        }),
        ('Informations professionnelles', {
            'fields': ('entreprise', 'poste')
        }),
        ('Statut', {
            'fields': ('actif', 'date_inscription')
        }),
    )

    # Tri par défaut
    ordering = ('-date_inscription',)

    # Nombre d'éléments par page
    list_per_page = 20

    # Actions personnalisées
    actions = ['activer_participants', 'desactiver_participants']

    def activer_participants(self, request, queryset):
        """Active les participants sélectionnés"""
        updated = queryset.update(actif=True)
        self.message_user(request, f"{updated} participant(s) activé(s) avec succès.")
    activer_participants.short_description = "Activer les participants sélectionnés"

    def desactiver_participants(self, request, queryset):
        """Désactive les participants sélectionnés"""
        updated = queryset.update(actif=False)
        self.message_user(request, f"{updated} participant(s) désactivé(s) avec succès.")
    desactiver_participants.short_description = "Désactiver les participants sélectionnés"
