# AstroPhoto

AstroPhoto est un prototype Python d’outils pour l’astrophotographie. Il regroupe des calculs liés au champ d’un appareil photo, des récupérations d’éphémérides en ligne et des essais de contrôle de caméras.

> **État du projet :** prototype en développement. Les dépendances Python sont listées dans des fichiers requirements, mais il n’y a pas encore de paquet installable ni de tests automatisés. Les modules caméra restent expérimentaux et nécessitent le matériel compatible.

## Contenu

| Fichier | Rôle |
| --- | --- |
| `AstroPhoto.py` | Classes `APN`, `Telescope` et `AstroPhoto` : champs de vision prédéfinis, taille apparente de la Lune et échelle de pixel. |
| `ephemeris.py` | Récupération d’images d’éphémérides depuis AstroSurf et affichage avec Matplotlib. |
| `camera/abstract.py` | Interface abstraite utilisée par le backend OpenCV. |
| `camera/opencvCamera.py` | Essai de prise d’images avec une caméra accessible via OpenCV. |
| `camera/piCamera.py` | Essai de contrôle d’une caméra Raspberry Pi avec l’ancienne bibliothèque `picamera`. |

## Prérequis

Python 3 est nécessaire. Les bibliothèques nécessaires dépendent du module utilisé :

- Éphémérides : `numpy`, `Pillow`, `requests`, `matplotlib` et `geopy`.
- Caméra OpenCV : `numpy`, `matplotlib` et `opencv-python`.
- Caméra Raspberry Pi : `picamera` et un environnement Raspberry Pi compatible avec l’ancienne API. Cette API n’est pas prise en charge par tous les modèles et environnements récents.

Dans un environnement virtuel, installez les dépendances communes (éphémérides et backend OpenCV) depuis la racine du dépôt :

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pour le backend Raspberry Pi, installez aussi la dépendance optionnelle sur un système compatible :

```bash
python3 -m pip install -r requirements-pi.txt
```

Le fichier `requirements-pi.txt` contient `picamera==1.13`. Sur Raspberry Pi OS, la disponibilité de cette ancienne bibliothèque dépend du modèle de caméra et de la version du système ; l’installation système recommandée par Raspberry Pi peut être nécessaire. Le code `piCamera.py` utilise l’API legacy `picamera`, et non l’API récente `picamera2`.

## Éphémérides

Le module utilise le service de géocodage Nominatim de `geopy` et télécharge des images sur AstroSurf. Exemple d’utilisation après installation des dépendances :

```python
from ephemeris import EphemerisAstroSurf

ephemeris = EphemerisAstroSurf()
ephemeris.getPlanetsVisibility()
ephemeris.getEphemerisOfTheNight()
```

Une adresse peut être fournie à `EphemerisAstroSurf(address="...")`. La connexion Internet est nécessaire pour le géocodage et le téléchargement des images. L’affichage des graphiques nécessite un environnement capable d’ouvrir les fenêtres Matplotlib.

Autres méthodes disponibles : `getEphemerisSunrise()` et `getVisibilityOfJupiterAndTheRedSpot()`. Elles téléchargent également des images distantes.

## Calculs photo

Le module principal décrit des calculs pour les types de capteurs `"Large Format"` et `"APS-C"` et les focales listées dans `AstroPhoto.py`. Il contient aussi une classe `Telescope` qui calcule des grossissements à partir du diamètre du télescope.

Exemple d’utilisation des calculs :

```python
from AstroPhoto import APN, AstroPhoto, Telescope

camera = APN("canon200D", "APS-C", 4000, 6000, 3.75)
astrophoto = AstroPhoto(camera)
print(astrophoto.getFieldAPN(100))
print(astrophoto.getPixelScale(100, unit="arcsec"))
print(astrophoto.getMoonSizeOnSensor(100))

telescope = Telescope(diam=150, focal=1800)
print(telescope.gMin, telescope.gMax)
```

Les focales et types de capteurs reconnus sont prédéfinis dans `AstroPhoto.py`. Une valeur non prise en charge provoque une `ValueError`.

## Caméras

Les classes OpenCV et Raspberry Pi sont des essais matériels, pas des backends prêts à l’emploi. Elles nécessitent une caméra compatible et les bibliothèques correspondantes. Le backend Raspberry Pi dépend en particulier de l’ancienne API `picamera`.

## Limites connues

- **Éphémérides à position fixe :** l’adresse est géocodée, mais ses coordonnées ne sont pas utilisées dans les URL AstroSurf. Les images du site correspondent à une position d’observation fixe.
- **Capture d’image à implémenter :** `AstroPhoto.getFrame()` n’est pas implémentée ; utilisez directement un backend caméra.
- **Backend Raspberry Pi expérimental :** il dépend de l’ancienne API `picamera`, incompatible avec certains modèles de Raspberry Pi et environnements récents.
- **Packaging et tests absents :** le dépôt ne fournit pas de paquet installable ni de tests automatisés.

Les téléchargements d’images ont un délai d’expiration et vérifient le statut HTTP ; les erreurs réseau sont propagées à l’appelant.

## Sources astronomiques

- [Guide du ciel — objets Messier](http://www.leguideduciel.net/ephemerides/messiernumero.php)
- [Astronomie Ain — almanach graphique](https://astronomie-ain.fr/ephemerides_data/almanach_graphique_2020.png)
- [Telescopius](https://telescopius.com/)
- [AstroSurf — éphémérides](http://www.astrosurf.com/ephem/)
