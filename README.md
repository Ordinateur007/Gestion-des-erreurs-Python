# 🐍 Python avancé — Gestion des erreurs et des exceptions

Bienvenue dans ce dépôt consacré à la gestion des erreurs et des exceptions en Python !

Ce projet rassemble les solutions de cinq exercices pratiques ainsi qu'un atelier complet intitulé **« La saisie fiable des livraisons »**, réalisé dans le cadre de l'apprentissage du Python avancé.

L'objectif de ce dépôt n'est pas seulement de proposer des solutions, mais aussi de permettre à toute personne qui le consulte de comprendre les notions abordées, d'apprendre à les utiliser et de progresser dans sa maîtrise de Python.

---

## 🎯 Objectifs du dépôt

À travers les exercices et le livrable, ce dépôt permet de découvrir et de mettre en pratique plusieurs notions essentielles :

- Comprendre le fonctionnement des exceptions en Python.
- Utiliser `try`, `except`, `else` et `finally`.
- Identifier et gérer les erreurs de conversion avec `ValueError` et `TypeError`.
- Lever volontairement une exception avec `raise`.
- Créer et utiliser des exceptions personnalisées.
- Vérifier et sécuriser les saisies de l'utilisateur.
- Utiliser des fonctions pour organiser son programme.
- Construire des programmes capables de gérer les mauvaises saisies sans s'interrompre brutalement.

## 📂 Organisation du dépôt

Le dépôt est organisé autour de six fichiers Python.

| Fichier | Description |
|---|---|
| `exercice1_convertir_note.py` | Conversion et validation d'une note sur 20. |
| `exercice2_predire_avant_execution.py` | Compréhension de l'ordre d'exécution de `try`, `except`, `else` et `finally`. |
| `exercice3_moyenne_valide.py` | Calcul d'une moyenne en ignorant les valeurs invalides. |
| `exercice4_calculer_imc.py` | Calcul de l'IMC avec vérification des paramètres et utilisation de `raise`. |
| `exercice5_reservations_car.py` | Gestion des réservations avec une exception personnalisée. |
| `livrable_atelier1.py` | Programme complet de saisie et de gestion des livraisons de Yonnee Express. |

## 📚 Présentation des exercices

### Exercice 1 — Convertir une note

L'objectif est de créer une fonction capable de convertir une note saisie sous forme de texte en nombre décimal.

Le programme accepte :
- Les virgules ou les points comme séparateurs décimaux.
- Les espaces autour de la saisie.
- Les notes comprises entre 0 et 20.

Il doit également gérer les saisies incorrectes.

**Notions étudiées :** `float()`, `strip()`, `replace()`, `try` et `except`.

### Exercice 2 — Prédire avant d'exécuter

Cet exercice consiste à comprendre le comportement d'un programme avant même son exécution.

Il permet notamment d'observer le rôle des différents blocs de gestion des exceptions et de comprendre comment Python traite les divisions entières, y compris avec des nombres négatifs.

**Notions étudiées :** `try`, `except`, `else`, `finally` et `//`.

### Exercice 3 — Calculer une moyenne malgré les valeurs invalides

Le programme reçoit une liste de valeurs contenant aussi bien des nombres valides que des données incorrectes.

Il doit :
- Convertir les valeurs exploitables.
- Ignorer les valeurs invalides.
- Calculer la moyenne des valeurs valides.
- Compter le nombre de valeurs rejetées.

**Notions étudiées :** les listes, les boucles, les conversions, les exceptions et les tuples.

### Exercice 4 — Calculer l'indice de masse corporelle (IMC)

L'objectif est de créer une fonction qui calcule l'IMC à partir du poids et de la taille.

Le programme doit vérifier que les paramètres respectent les conditions demandées et lever une exception `ValueError` lorsque les valeurs sont incorrectes.

**Notions étudiées :** les fonctions, les conditions, les calculs et `raise`.

### Exercice 5 — Gérer les réservations d'un car

Cet exercice consiste à développer un système de réservation qui tient compte du nombre de places disponibles.

Une exception personnalisée, `PlacesInsuffisantesError`, est créée pour signaler les demandes qui dépassent les capacités du car.

**Notions étudiées :** les exceptions personnalisées, les classes, `raise` et la gestion des erreurs.

---

## 🚚 Présentation du livrable — Yonnee Express

Le livrable constitue la mise en pratique principale du chapitre.

Il consiste à développer un programme de saisie fiable des livraisons pour une entreprise fictive appelée **Yonnee Express**.

Le programme permet de saisir plusieurs livraisons en demandant :

- La date de livraison ;
- Le quartier de destination ;
- Le poids du colis ;
- La valeur du colis.

Il vérifie ensuite les informations saisies, calcule automatiquement les frais de livraison et affiche un récapitulatif de toutes les opérations.

### Règles de tarification

| Quartier | Tarif de base |
|---|---:|
| Médina | 1 000 F |
| Plateau | 1 500 F |
| Yoff | 2 000 F |
| Parcelles | 2 000 F |
| Pikine | 2 500 F |

Un supplément de **500 F** est appliqué lorsque le poids du colis dépasse 5 kg.

La valeur du colis doit être comprise entre 500 F et 500 000 F. La date doit respecter le format JJ/MM/AAAA et ne pas être dans le futur.

### Fonctionnalités principales

- Vérification des dates avec le module `datetime`.
- Contrôle des montants et des poids.
- Reconnaissance des quartiers sans tenir compte des majuscules et minuscules.
- Calcul automatique des frais de livraison.
- Gestion des erreurs de saisie avec des messages explicites.
- Affichage d'un récapitulatif et du total des frais.
- Gestion des interruptions avec `KeyboardInterrupt` et `EOFError`.

Ce livrable permet de réunir plusieurs notions du chapitre dans un seul programme concret.

---

## ⚙️ Installation et exécution

### Prérequis

- Python 3.12 ou une version plus récente.
- Un éditeur de code comme Visual Studio Code.
- Git (facultatif pour consulter et exécuter les fichiers).

### Récupérer le projet

Clonez le dépôt :

```bash
git clone URL_DE_VOTRE_DEPOT
```

Accédez ensuite au dossier :

```bash
cd NOM_DU_DEPOT
```

### Exécuter un exercice

Par exemple :

```bash
python exercice1_convertir_note.py
```

Pour lancer le livrable :

```bash
python livrable_atelier1.py
```

Chaque fichier peut être exécuté indépendamment.

---

## 💡 Conseils pour apprendre avec ce dépôt

Si vous découvrez la gestion des exceptions en Python, voici une progression conseillée :

1. Commencez par lire le code de l'exercice 1.
2. Essayez de comprendre le rôle de chaque instruction.
3. Exécutez les programmes avec des saisies correctes et incorrectes.
4. Modifiez certaines valeurs pour observer les réactions du programme.
5. Passez progressivement aux exercices suivants.
6. Terminez par le livrable Yonnee Express, qui rassemble les notions étudiées.

**Un conseil :** ne vous contentez pas de copier le code. Essayez de comprendre pourquoi chaque exception est utilisée et dans quelle situation elle intervient.

---

## 🌱 Pourquoi ce dépôt ?

Ce dépôt s'inscrit dans une démarche d'apprentissage continu de la programmation Python.

Il a pour vocation de partager des travaux pratiques, de faciliter la compréhension des notions abordées et de permettre à d'autres apprenants de disposer d'une base pour leurs propres expérimentations.

Les corrections proposées constituent des supports d'apprentissage : elles peuvent être testées, améliorées et adaptées.

**Apprendre à programmer, ce n'est pas seulement écrire du code qui fonctionne. C'est aussi savoir anticiper les erreurs, les comprendre et construire des programmes capables d'y faire face.**

---

⭐ Merci de visiter ce dépôt ! Bonne exploration et bon apprentissage de Python.
