# Sécurité : Yeti rich club

**Ce dépôt est public.** Ce document contient des règles générales. Ne jamais y décrire une faille, un réglage sensible ou un point à corriger : le signaler à Thibaud en privé.

## Règles
- Aucun secret dans le dépôt, l'historique Git, une capture ou un commentaire. Seules les clés prévues pour être publiques vont dans `config.js`.
- Le navigateur n'est jamais cru : scores, tours de jeu et droits se vérifient côté serveur.
- Le site n'appelle que des fonctions `public.yeti_*`. Le schéma `yeti_private` reste inaccessible depuis le navigateur.
- Toute nouvelle fonction SQL `security definer` fixe son `search_path`, vérifie l'accès du joueur, retire les droits par défaut et n'accorde que le nécessaire.
- Tout texte écrit par un joueur (nom, message, surnom) est échappé avant affichage.
- Une donnée cachée du jeu, comme la main d'un adversaire, ne part jamais vers le navigateur.
- Les actions d'admin et de modération sont contrôlées côté serveur, pas seulement masquées à l'écran.

## En cas de doute
Arrêter, ne rien publier et prévenir Thibaud. Un secret publié par erreur doit être remplacé : le supprimer du code ne suffit pas.
