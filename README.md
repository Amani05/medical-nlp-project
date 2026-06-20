# Mini projet NLP médical

## Objectif

Ce projet permet d’analyser automatiquement des textes médicaux en français et d’extraire des informations importantes comme les symptômes, diagnostics, traitements, antécédents et examens médicaux.

## Technologies utilisées

- Python
- Expressions régulières
- JSON
- Traitement du langage naturel

## Exemple de texte analysé

Le patient présente une fièvre, une toux et une fatigue depuis 3 jours.  
Il a un antécédent d’asthme. Diagnostic probable : bronchite aiguë.  
Traitement prescrit : paracétamol, repos et hydratation.

## Résultat

Le programme extrait automatiquement :

- symptômes
- diagnostics
- traitements
- antécédents
- examens médicaux

## Améliorations possibles

- Utiliser spaCy pour l’extraction d’entités médicales
- Utiliser CamemBERT ou BioBERT
- Ajouter une interface web avec Streamlit
- Connecter le projet à une base de données