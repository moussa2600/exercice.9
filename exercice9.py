import secrets
import string

def generer_mot_de_passe(longueur=16):
    # Définition des caractères autorisés
    alphabet = string.ascii_letters + string.digits + string.punctuation
    
    # Génération sécurisée
    mot_de_passe = ''.join(secrets.choice(alphabet) for i in range(longueur))
    
    return mot_de_passe

# --- Test du script ---
nb_caracteres = 20
mon_password = generer_mot_de_passe(nb_caracteres)

print(f"Mot de passe généré ({nb_caracteres} caractères) : {mon_password}")