# Outils d'analyse spectrale pour l'étude de l'orchestration

Trois outils web autonomes (HTML/JavaScript), sans installation ni serveur :

- **SfCompare** (`sfcompare.html`) : comparaison spectrale de plusieurs sons (live, scroll, statique ; enveloppes LPC et cepstrales).
- **Partiels communs** (`partiels-communs.html`) : détection des partiels partagés entre plusieurs sons.
- **Spectrum Viewer** (`spectrum-viewer.html`) : visualisation du catalogue FullSOL2020 (dossier `catalogue/`), d'un fichier catalogue local (`*_spectrum.txt`) ou d'un fichier audio, avec notation des partiels. Lien direct vers un instrument : `spectrum-viewer.html?cat=Violin`.

Les sons sont analysés localement dans le navigateur : rien n'est envoyé sur internet.

Utilisation : ouvrir `index.html`, ou la version en ligne via GitHub Pages.

## Sessions (SfCompare et Partiels communs)

Le bouton de sauvegarde produit un petit fichier `.json` : il contient les réglages et le **nom** des sons, pas les sons eux-mêmes. La dernière session est aussi gardée dans le navigateur et proposée à la visite suivante.

Pour rouvrir une session, l'outil demande le dossier où se trouvent les sons (n'importe quel dossier parent convient, par exemple la racine de la banque de sons). Une page web n'a pas le droit d'ouvrir seule des fichiers de l'ordinateur : il faut donc les lui montrer. Le navigateur peut alors annoncer qu'il va « importer » les fichiers du dossier. C'est sa formule habituelle : les fichiers sont lus localement et **rien n'est envoyé sur internet**. Seuls ceux dont le nom correspond à la session sont utilisés.

## Catalogue

Le menu du viewer est construit à partir de `catalogue/index.json`. Après avoir ajouté ou retiré un fichier `*_spectrum.txt`, lancer `python3 make_catalogue_index.py` pour régénérer ce fichier.
