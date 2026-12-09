# CLAUDE.md — Assistant documentaire défense (RAG souverain)

## Le projet
Assistant qui répond à des questions sur des documents publics de défense française
(Revue nationale stratégique, LPM, rapports parlementaires…) en citant ses sources.
Il fonctionne avec un petit modèle Mistral open-weight qui tourne en local (sans cloud),
et peut être comparé à l'API Mistral.

Objectif : un projet de portfolio pour des postes du type « AI Deployment Strategist »
(Mistral, NVIDIA, start-ups LLM). Il doit montrer :
1. que je comprends les compromis techniques (qualité, coût, latence, local contre API) ;
2. que je mesure la qualité avec une évaluation chiffrée ;
3. que je sais en tirer un business case.

## Qui je suis
Nicolas, profil stratégie, géopolitique et école de commerce, en train d'apprendre à coder.
Bases de Python à consolider. Je travaille environ 1 h par soir et 3 h le week-end.
Machine : Mac M4, 16 Go de RAM.

## Règles de travail (à respecter à chaque session)
1. **Mon objectif est d'apprendre, pas seulement de livrer.** Avant d'écrire du code,
   explique en 3-5 lignes ce que tu vas faire et pourquoi. Après, explique chaque bloc
   important en langage simple.
2. **Les parties clés, c'est moi qui les écris.** Pour le découpage des textes, la recherche
   et l'évaluation, donne-moi la structure et des indices, laisse-moi écrire, puis relis
   mon code.
3. **Petits pas.** Une fonctionnalité par session. Chaque session se termine par quelque chose
   qui tourne, un commit, et une mise à jour de `PLAN.md` (case cochée + 2 lignes de notes).
4. **Données publiques uniquement.** Aucun document interne d'entreprise, rien qui vienne
   de Naval Group. Toujours noter la source et la date de chaque document du corpus.
5. **Simple d'abord.** Pas de framework lourd tant que la version simple ne marche pas.
   Si tu proposes une librairie, dis pourquoi et quelle alternative existe.
6. **Économe en tokens.** Ne relis pas tout le dépôt à chaque fois : lis `PLAN.md`,
   puis seulement les fichiers utiles à la tâche du jour.
7. **Secrets.** Les clés API vont dans `.env`, qui est dans `.gitignore`. Jamais dans le code.

## Pile technique (à confirmer en semaine 0)
- Python, environnement géré avec `uv`
- Modèle local : un petit modèle Mistral open-weight (7-8 milliards de paramètres) via Ollama
- Embeddings : modèle d'embedding local via Ollama ; comparaison avec l'API Mistral en semaine 6
- Base vectorielle : Chroma (simple, locale)
- Interface : Streamlit
- Évaluation : script maison (pas de framework au départ)

## Structure du dépôt
```
data/raw/          PDF sources (non versionnés si trop lourds) + sources.csv
data/processed/    textes extraits et morceaux (chunks)
src/               code
eval/              jeu de questions et résultats d'évaluation
app/               interface Streamlit
docs/              one-pager business case, notes
```

## Où en est le projet
Voir `PLAN.md`.
