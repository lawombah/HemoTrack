from django.db import models

class Donneur(models.Model):

    GROUPES_SANGUINS = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    ]

    STATUTS = [
        ('actif', 'Actif'),
        ('inactif', 'Inactif'),
        ('suspendu', 'Suspendu'),
    ]

    nom                = models.CharField(max_length=100)
    prenom             = models.CharField(max_length=100)
    date_naissance     = models.DateField()
    sexe               = models.CharField(max_length=1)
    groupe_sanguin     = models.CharField(max_length=3, choices=GROUPES_SANGUINS)
    telephone          = models.CharField(max_length=20, blank=True)
    email              = models.EmailField(blank=True)
    ville              = models.CharField(max_length=100, blank=True)
    poids_kg           = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    antecedents        = models.TextField(blank=True)
    statut             = models.CharField(max_length=10, choices=STATUTS, default='actif')
    nb_dons            = models.IntegerField(default=0)
    dernier_don        = models.DateField(null=True, blank=True)
    notification_email = models.BooleanField(default=True)
    notification_sms   = models.BooleanField(default=True)
    cree_le            = models.DateTimeField(auto_now_add=True)
    modifie_le         = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'donneurs'
        ordering = ['-cree_le']

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.groupe_sanguin})"
