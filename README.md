# Lab 4 — Contrôle du flux : if / for / while

## Objectif
Manipuler `if`, `while`, `for`, `range()` et `enumerate()`, puis appliquer
ces notions dans un mini-projet de gestion de notes.

## Fichiers
- `lab4_flux.py` : validation d'une note avec if / elif / else.
- `lab4_while.py` : saisie de messages jusqu'au mot-clé `stop`.
- `lab4_for_range.py` : boucle for avec range().
- `lab4_enumerate.py` : index et valeur avec enumerate().
- `mini_notes.py` : saisie et évaluation de plusieurs notes.

## Règles du mini-projet
- Les notes sont comprises entre 0 et 20.
- Un étudiant est admis à partir de 10.
- La saisie s'arrête avec `stop` ou après 10 notes.
- La moyenne et la mention globale sont affichées à la fin.

## Exécution
Dans un terminal ouvert dans ce dossier, exécuter :

```bash
python lab4_flux.py
python lab4_while.py
python lab4_for_range.py
python lab4_enumerate.py
python mini_notes.py
```

Si nécessaire, remplacer `python` par `python3`.

## Tests conseillés
Tester avec les notes 8, 10 et 15, une saisie non numérique et une note
hors plage, comme 25.
