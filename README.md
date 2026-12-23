# Outil mercato trail — Distances+

Suivi évolutif du mercato trail, type Free Trail, à terme publiable sur le WordPress de Distances+.

## Principe éditorial (correction de Nicolas, 22/12/2026)

Deux choses différentes, jamais mélangées :

1. **Classement des teams Enduraw T4 : figé.** Index relevés le 16/12/2026, effectifs 2026. Les départs et arrivées 2027 ne modifient pas ce classement, on ne recalcule pas les notes.
2. **Mercato : suivi séparé et évolutif.** À chaque information **officielle**, on ajoute qui part et qui arrive dans chaque équipe. Les signaux non officiels (rumeurs, « nouveau chapitre » sans annonce, destinations supposées) restent internes dans le registre mercato et n'entrent jamais dans cet outil public.

## Fichiers

- `donnees.json` : la source unique à mettre à jour. Structure : `classement_fige` (date, source, mention, 30 teams avec effectifs 2026), `mercato` (liste des mouvements officiels), `maj` (date de mise à jour).
- `template.html` : gabarit de la page (charte Distances+ bleu #0726DB, vert #00E6A6, blanc).
- `index.html` : page autonome générée, données embarquées. Fonctionne en local, en pièce jointe et en embed.
- `generer.py` : régénère `index.html` depuis `donnees.json` + `template.html`.

## Mettre à jour à chaque info officielle

1. Vérifier que l'information est officielle : annonce par l'athlète, l'équipe ou la marque, ou reprise par un média de référence citant l'annonce. Sinon, elle reste un signal interne, on n'y touche pas ici.
2. Ajouter une entrée en tête de la liste `mercato` dans `donnees.json` :

```json
{
  "date": "2027-01-05",
  "athlete": "Prénom Nom",
  "drapeau": "🇫🇷",
  "type": "arrivée",
  "depart": "Ancienne équipe ou null",
  "arrivee": "Nouvelle équipe ou null",
  "statut": "officiel",
  "note": "Précision utile : durée, date d'effet, sponsor secondaire…",
  "source": "Registre mercato Distances+",
  "lien": "https://lien-de-l-annonce"
}
```

   `type` vaut `départ`, `arrivée`, `prolongation` ou `retraite`. Destination inconnue : `arrivee: null`, la page affiche « destination non annoncée ». Orthographe du nom vérifiée avant saisie.
3. Mettre `maj` à la date du jour.
4. Régénérer la page, une commande :

```bash
python3 ~/workspace/mercato-trail-outil/generer.py
```

5. Republier `index.html` là où il est hébergé (voir ci-dessous). Le classement figé, lui, ne change jamais : une nouvelle édition Enduraw donnera un nouveau `classement_fige`, daté, sans toucher à l'historique mercato.

## Publier sur WordPress

Deux voies, au choix de l'équipe :

- **Iframe** (recommandée) : héberger `index.html` sur un espace accessible (média WordPress, sous-domaine, ou hébergement statique), puis dans l'article ou la page WordPress, bloc « HTML personnalisé » :

```html
<iframe src="URL_DE_LA_PAGE" style="width:100%;height:1400px;border:0" loading="lazy" title="Mercato trail 2027 — Distances+"></iframe>
```

  À chaque mise à jour, remplacer le fichier hébergé : l'article n'a pas à être retouché.

- **Bloc HTML direct** : coller le contenu de `index.html` dans un bloc « HTML personnalisé ». Fonctionne car la page est autonome (CSS/JS inline, données embarquées), mais chaque mise à jour impose de recoller tout le bloc, et certains thèmes filtrent le JavaScript : tester avant de choisir cette voie.

## Vues de la page

- **Mercato 2027** : fil chronologique officiel, filtres par type (départs, arrivées, prolongations, retraites) et par équipe, recherche par athlète.
- **Équipes** : une carte par team, effectif 2026 figé, départs officiels barrés et étiquetés, arrivées officielles ajoutées, compteurs. Les teams du mercato hors classement T4 ont aussi leur carte.
- **Classement T4 figé** : tableau ITRA/UTMB au 16/12/2026, avec la mention explicite que les mouvements 2027 n'y changent rien.

## Effectifs de référence (22/12/2026)

Les effectifs 2026 affichés dans la vue Équipes viennent de la liste WordPress collée par Nicolas le 22/12/2026, sauvegardée telle quelle dans `liste-nicolas-wordpress.html` : 30 équipes, 676 entrées athlètes, avec sexe, pays, index UTMB et indice ITRA. Elle remplace les effectifs Enduraw dans `donnees.json` ; les rangs et notes du classement T4 restent ceux d'Enduraw, figés au 16/12/2026. Écart principal avec Enduraw : NNormal compte 6 athlètes chez Nicolas contre 7 chez Enduraw (Tofol Castanyer absent de sa liste). Neuf athlètes figurent dans deux équipes dans sa liste, comme chez Enduraw. Ida Amelie Robsahm (Asics) est annotée « décédée en septembre 2026 », mention affichée sobrement.

## Hébergement — GitHub Pages

- Dépôt : `distances-plus/mercato-trail` (branche `main`, racine).
- URL publique : `https://distances-plus.github.io/mercato-trail/` (l'iframe WordPress pointe ici).
- `index.html` doit rester à la racine du dépôt : GitHub Pages le sert tel quel après le push.
- Mettre à jour : modifier `donnees.json`, lancer `python3 generer.py`, commiter `index.html` (et les sources), pousser sur `main`. Déploiement en ~1 minute, puis cache CDN GitHub de 10 minutes maximum (`max-age=600`).
- Ne pas supprimer `index.html` : une page d'erreur 404 s'afficherait à la place dans l'iframe.
