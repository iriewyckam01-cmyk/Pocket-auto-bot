# Pocket Auto Bot — prototype démo

## Ce que contient cette version
- Tableau de bord web Streamlit.
- Analyse technique illustrative : EMA 9/21, momentum et RSI 14.
- Score heuristique sur 100 (ce n'est PAS une probabilité de réussite).
- Exécution automatique de transactions **simulées** avec expiration 15/30/60 s.
- Historique WIN/LOSS, solde démo et arrêt d'urgence.
- Adaptateur Pocket Option volontairement désactivé.

## Installation sur ordinateur ou VPS
1. Installer Python 3.10 ou plus récent.
2. Ouvrir un terminal dans le dossier du projet.
3. Installer les dépendances :
   `python -m pip install -r requirements.txt`
4. Démarrer :
   `streamlit run app.py`
5. Ouvrir l'adresse locale affichée par Streamlit.

## Utilisation sur iPhone
Le projet doit être lancé sur un ordinateur ou un VPS. Ouvre ensuite l'adresse HTTPS du tableau de bord dans Safari. Le téléphone seul ne peut pas héberger durablement ce serveur sans environnement supplémentaire.

## Limite importante — ordres réels
Cette version n'envoie aucun ordre à Pocket Option. La vidéo montre une interface qui affiche un signal PUT, un score 94 et des confirmations de transactions, mais elle ne révèle ni l'algorithme ni le mécanisme d'exécution.

Ne pas utiliser de bibliothèques non officielles, de cookies de session, de mots de passe ou de codes OTP pour contourner l'absence d'une interface documentée. Les conditions publiques de Pocket Option indiquent que les résultats d'opérations réalisées avec un logiciel de bot non autorisé peuvent être annulés/révisés.

Avant tout développement d'un connecteur réel, il faut confirmer avec Pocket Option le mécanisme officiellement autorisé pour le type de contrat de la vidéo : option à expiration fixe 15 secondes sur NZD/JPY OTC. Un Expert Advisor MT5 n'est pas automatiquement compatible avec ce contrat OTC à expiration fixe.

## À savoir
- Les cours sont générés aléatoirement ; ils ne proviennent pas de Pocket Option.
- Les gains/pertes sont fictifs.
- Le score est une règle technique expérimentale, pas une garantie.
- Aucun résultat de cette simulation ne prouve une rentabilité future.

## Utilisation depuis un iPhone (sans installer Python)

Le plus simple est d'héberger ce projet sur Streamlit Community Cloud :

1. Décompresser le ZIP sur un ordinateur (ou dans une application Fichiers capable de gérer les ZIP).
2. Créer un dépôt GitHub privé ou public et y envoyer tous les fichiers du projet, y compris `app.py`, `engine/`, `adapters/`, `requirements.txt` et `.streamlit/`.
3. Depuis Safari, ouvrir `https://share.streamlit.io/`, se connecter avec GitHub, puis choisir **New app**.
4. Sélectionner le dépôt, la branche et le fichier principal `app.py`, puis lancer le déploiement.
5. Une fois l'application en ligne, ouvrir son URL HTTPS dans Safari sur l'iPhone.
6. Dans Safari, toucher **Partager** puis **Sur l'écran d'accueil** (le libellé peut varier selon iOS), puis **Ajouter**.

L'application s'ouvrira ensuite depuis une icône comme un raccourci web. Elle reste une application Web : elle nécessite Internet et l'hébergement doit rester disponible.

### Limites sur iPhone
- L'iPhone n'héberge pas lui-même le moteur Python : le code tourne sur le serveur distant.
- Streamlit peut suspendre une application gratuite inactive et la reprise peut prendre un peu de temps.
- Cette version est une simulation : le flux de prix est aléatoire, aucun prix Pocket Option n'est lu et aucun ordre réel n'est envoyé.
- N'ajoute aucun mot de passe, cookie, code OTP ou jeton de session Pocket Option au projet.
