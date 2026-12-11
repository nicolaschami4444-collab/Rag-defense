# PLAN.md — Assistant documentaire défense (RAG souverain)

Rythme visé : ~8 h par semaine (1 h par soir + 3 h le week-end).
Règle : chaque semaine se termine par quelque chose qui tourne et un commit.
Après chaque session : cocher, et ajouter 2 lignes dans « Notes ».

---

## Semaine 0 — Installation (avant janvier, ~3 h)
- [x] Créer le dépôt GitHub `rag-defense` (public) et le cloner
- [x] Installer `uv`, Python, Ollama, Claude Code
- [x] Télécharger un petit modèle Mistral et un modèle d'embedding avec Ollama ; vérifier qu'ils tournent sur le Mac
- [ ] Créer une clé API Mistral (pour la comparaison en semaine 6), la mettre dans `.env`
- [x] Copier `CLAUDE.md` et `PLAN.md` dans le dépôt, premier commit
- **Livrable :** le modèle local répond à « Bonjour » depuis un script Python de 10 lignes

## Semaine 1 — Le corpus
- [ ] Choisir 10 à 20 documents publics (Revue nationale stratégique, LPM 2024-2030, rapports des commissions défense de l'Assemblée et du Sénat…)
- [ ] Les télécharger dans `data/raw/` et remplir `sources.csv` (titre, auteur, date, URL)
- [ ] Script qui extrait le texte des PDF et le sauvegarde dans `data/processed/`
- **Je dois comprendre :** pourquoi certains PDF s'extraient mal (scans, tableaux, colonnes)
- **Livrable :** tous les textes extraits, avec un rapport du nombre de pages et de caractères par document

## Semaine 2 — Le découpage (chunking)
- [ ] Découper chaque texte en morceaux de taille fixe avec chevauchement
- [ ] Garder pour chaque morceau : document source, page, position
- [ ] Tester 2 tailles de morceaux et regarder des exemples à la main
- **Je dois comprendre :** pourquoi on découpe, et ce qu'on perd avec des morceaux trop petits ou trop grands
- **Livrable :** un fichier de morceaux avec leurs métadonnées

## Semaine 3 — Embeddings et recherche
- [ ] Calculer les embeddings des morceaux et les stocker dans Chroma
- [ ] Fonction `rechercher(question, k=5)` qui renvoie les 5 morceaux les plus proches
- [ ] Tester 10 questions à la main : les bons passages remontent-ils ?
- **Je dois comprendre :** ce qu'est un embedding, la similarité entre vecteurs, pourquoi une recherche par sens fonctionne mieux qu'une recherche par mots-clés (et quand elle échoue)
- **Livrable :** une recherche qui renvoie des passages pertinents avec leur source

## Semaine 4 — La réponse générée, avec sources
- [ ] Construire le prompt : question + passages retrouvés + consigne « réponds uniquement à partir de ces passages, cite tes sources, dis "je ne sais pas" sinon »
- [ ] Générer la réponse avec le modèle local
- [ ] Afficher la réponse avec ses citations (document, page)
- **Je dois comprendre :** les hallucinations, et pourquoi le RAG les réduit sans les supprimer
- **Livrable :** un outil en ligne de commande qui pose une question et répond avec ses sources

## Semaine 5 — L'évaluation (le cœur du projet)
- [ ] Écrire 50 questions avec leur bonne réponse et le document attendu (`eval/questions.csv`) ; inclure 10 questions pièges sans réponse dans le corpus
- [ ] Script d'évaluation qui mesure : bonne source retrouvée (%), réponse juste (%), « je ne sais pas » quand il faut (%), temps de réponse
- [ ] Premier tableau de résultats
- **Je dois comprendre :** pourquoi une démo ne prouve rien sans évaluation, et comment construire un jeu de test honnête
- **Livrable :** `eval/resultats_v1.md` avec les chiffres de référence

## Semaine 6 — Améliorer et comparer
- [ ] Tester une amélioration à la fois (taille des morceaux, nombre de passages, prompt) et la mesurer
- [ ] Comparer le modèle local et l'API Mistral : qualité, temps de réponse, coût pour 1 000 questions
- **Je dois comprendre :** les compromis local contre API (souveraineté, coût, qualité, latence) — c'est exactement la discussion qu'on aura en entretien
- **Livrable :** un tableau comparatif « local / API » dans `eval/`

## Semaine 7 — Interface et démo en ligne
- [ ] Interface Streamlit : question, réponse, sources cliquables
- [ ] Mettre en ligne une version de démo (avec l'API, puisque le modèle local ne tourne que sur le Mac)
- **Livrable :** un lien de démo à partager

## Semaine 8 — Présenter le projet
- [ ] README clair : problème, solution, architecture (schéma), résultats d'évaluation, limites
- [ ] One-pager business case dans `docs/` : heures d'analyste gagnées, coût, conditions de déploiement dans un ministère (sur site, déconnecté), risques
- [ ] Vidéo de démo de 2 minutes
- [ ] Post LinkedIn
- **Livrable :** un projet que je peux présenter en 5 minutes en entretien

---

## Pour aller plus loin (après la semaine 8)
- Recherche hybride (mots-clés + sens) et reclassement des passages
- Questions en anglais sur un corpus français
- Ajout de documents européens (OTAN, UE) et filtrage par source ou par date
- Agent de veille qui ajoute automatiquement les nouveaux rapports au corpus

## Notes
<!-- Après chaque session : date, ce qui a été fait, ce qui bloque (2 lignes max) -->
- 2026-12-11 : uv 0.13.13, Ollama, ministral-3:8b (6 Go) et bge-m3 (1,2 Go) installés ; premier mot en moins de 1 s. `bonjour.py` répond via Python.
  Dépôt `Rag-defense` relié et premier push fait. Reste semaine 0 : clé API Mistral dans `.env`.
