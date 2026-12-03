# Calque « Quartiers en photo » : notes de travail (branche wip/quartiers-tokyo)

Ces notes ne vont pas sur `main`. Elles disent ce qui est vérifié, pour reprendre le travail s'il est interrompu.

## État au 3 décembre 2026

- `tokyo-quartiers.json` : 18 quartiers, 96 photos. Écrit par `wip-quartiers/build.py` (textes) à partir de
  `wip-quartiers/photos-commons.json` (métadonnées lues dans l'API de Wikimedia Commons : auteur, licence, date, adresses).
- `index.html`, `cities.json`, `README.md` : le calque (badge sur la carte, puce « Quartiers en photo » dans le menu,
  groupe dans la liste, recherche, fiche avec galerie et sections, visionneuse).

## Vérifié

- Photos : les 96 vignettes (500 px), les 96 images de 1280 px et les 96 pages de fichier répondent 200 (curl) ;
  les 96 vignettes se chargent dans un vrai navigateur (Chromium, 1280×800 et 390×844). Chaque photo a été regardée
  (planches de contrôle) pour confirmer qu'elle montre bien son quartier.
- Faits : chaque fiche cite les pages lues le 3 décembre 2026 (`source`). Coordonnées : OpenStreetMap via Nominatim (`coordinateSource`).
- En local (http://127.0.0.1:8765), bureau et téléphone : chargement, lieux, zones, métro, hébergements et autres villes
  inchangés ; puce qui masque et affiche le calque ; fiche ouverte par la carte, la liste, la recherche et un lien partagé ;
  visionneuse ; aucune erreur dans la console.

## Écarté

- Akihabara : une photo de nuit en PNG (2,1 Mo à 1280 px), trop lourde.
- Odaiba : « Life-Sized Unicorn Gundam Statue.jpg », lieu non confirmé par Commons (description « taken in Japan »).
- Ginza, Ikebukuro, Tsukiji : trois photos faibles remplacées ou retirées.

## Non vérifié, donc absent ou signalé comme tel dans les fiches

- Tarifs de Tokyo City View, de la Tokyo Tower et de Sunshine 60 ; Sky Deck de Roppongi ; illuminations d'hiver de Nakameguro ;
  éclairages spéciaux du Rainbow Bridge ; décorations de Noël de Kōenji cette année ; heures des boutiques de Tsukiji.
- Règles de l'appareil photo sur le toit de Shibuya Sky : source secondaire (dit dans la fiche).

## Reste à faire

- Publier sur `main` (après `git pull --rebase`), puis vérifier le site publié au bureau et au téléphone.
