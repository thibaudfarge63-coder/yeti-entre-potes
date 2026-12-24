---
name: verify
description: Vérifie le site Yeti rich club en local (moteurs de jeu, ordinateur, 375 px). À utiliser après toute modification et avant chaque mise en ligne.
---

# Vérifier le Yeti

⚠️ Le site local parle à la **vraie base**. Pendant un test : aucun score, message, salon, notification ni suppression. Si un test l'exige, demander d'abord à Thibaud.

1. Syntaxe : `for f in *.js; do node --check "$f" || echo "KO $f"; done`
2. Moteur du Risk : `node tests/risk-engine-test.mjs` (aucun ❌).
3. `python3 -m http.server 8765` en arrière-plan.
4. Moteur du Skull King : ouvrir http://localhost:8765/tests/skull-engine-test.html, aucun ❌.
5. Contrôle automatique : `python3 .claude/skills/verify/controle.py http://localhost:8765/`
   Sans Playwright, faire les mêmes contrôles dans le navigateur intégré de Claude.
6. **Regarder les captures** : un « OK » dit seulement qu'il n'y a ni erreur ni débordement.
7. Parcourir ce que la modification touche, sur ordinateur et à 375 px.
8. Arrêter le serveur.

## Derrière l'écran d'accès

Sans le code du club, seul l'écran « Entre potes seulement » s'affiche. Ne pas chercher le code et ne pas le demander dans le chat : Thibaud l'entre lui-même dans le navigateur, ou teste. Sinon, écrire « non testé : écrans du club ».

Les pages de `maquettes/` permettent de voir les cartes et la table de Skull King sans toucher à la base.

## Avant une mise en ligne

- Le numéro `?v=AAAAMMJJ-NN` a changé partout dans `index.html`, avec la même valeur. Exceptions actuelles : `chess-engine.js` et `chess-pieces.css`, en `?v=1`, à changer si on les modifie.
- Un changement de base a son fichier dans `supabase/`.

## Rendre compte

Tableau : contrôle, ordinateur, 375 px, résultat. Dire clairement ce qui n'a pas pu être testé.
