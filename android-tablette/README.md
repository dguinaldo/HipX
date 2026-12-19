# Écurie de la Clairière · tablette Android

Version du jeu adaptée aux tablettes Android tenues à l'horizontale.

## Installer sur la tablette

1. Copier `ecurie-clairiere-tablette.apk` sur la tablette (ou l'ouvrir depuis GitHub dans Chrome).
2. Ouvrir le fichier et autoriser l'installation depuis cette source quand Android le demande.

L'APK est signé avec une clé de débogage : il convient pour un usage familial ou des tests, pas pour le Play Store.

## Ce qui change par rapport à la version web

- **Écran** : paysage imposé, plein écran immersif, écran maintenu allumé, message « Tournez la tablette » en portrait.
- **Écurie** : outils de soin en colonne à gauche (pouce gauche), réserves à droite avec un compteur, destinations en haut à droite. Toutes les cibles font au moins 64 px.
- **Gestes** : brossage au doigt avec suivi fin du mouvement, zones de toucher agrandies pour la brosse, les sabots, les crottins et les récoltes de la ferme. Un seul doigt est pris en compte pour brosser.
- **En selle** : les quatre allures se choisissent d'un seul toucher en bas à gauche ; un grand bouton Saut à droite, et un toucher n'importe où sur la scène fait aussi sauter.
- **Pause** : bouton Pause en haut à droite ; « Rentrer » et « Abandonner » sont dans le panneau de pause pour éviter les sorties accidentelles. Le jeu se met en pause si l'application passe en arrière-plan.
- **Bouton retour Android** : met en pause ou reprend la balade, ramène à l'écurie depuis les autres écrans, réduit l'application depuis l'écurie.
- **Vibrations** courtes au saut, aux récoltes, aux soins et aux fautes (coupées avec le son).
- **Hors ligne** : polices et icônes embarquées, aucune connexion nécessaire.

## Reconstruire

La page `www/index.html` est générée à partir de `../ecurie-clairiere.html` :

```bash
python3 outils/generer-version-tablette.py ../ecurie-clairiere.html www/index.html
```

Puis, avec Node 20, un JDK 17 et le SDK Android (plateforme 34) :

```bash
npm ci && npx cap sync android && cd android && ./gradlew assembleDebug
```

Le workflow GitHub Actions `.github/workflows/android-tablette.yml` refait cette construction à chaque modification sur `main` et publie l'APK dans la version « tablette » du dépôt.

Le dossier `www/` peut aussi être hébergé tel quel (GitHub Pages, par exemple) : Chrome propose alors d'installer le jeu comme application, hors ligne.
