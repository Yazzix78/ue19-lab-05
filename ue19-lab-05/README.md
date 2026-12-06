# ue19-lab-05 – Générateur de blagues

Petite application **Python 3** qui interroge l'API publique **[JokeAPI](https://v2.jokeapi.dev)**
avec la librairie `requests` et affiche une blague aléatoire en français.

Labo 5 du cours UE19 – Gestion de la sécurité opérationnelle (HELMo).

## Fonctionnalités

- Appelle `https://v2.jokeapi.dev/joke/Any?lang=fr` (blagues filtrées : pas de contenu choquant).
- Gère les deux formats de blague : une seule phrase (`single`) ou question + chute (`twopart`).
- Affiche un message clair si l'API ne répond pas (code de sortie `1`).

## Fichiers

| Fichier | Rôle |
|---|---|
| `app.py` | le programme qui interroge l'API |
| `requirements.txt` | dépendances (`requests`) |
| `Dockerfile` | création de l'image du conteneur qui exécute `app.py` |
| `.github/workflows/docker-publish.yml` | GitHub Action : build → scan Trivy → publication sur GitHub Packages |

## Installation et lancement (sans Docker)

```bash
git clone https://github.com/Yazzix78/ue19-lab-05.git
cd ue19-lab-05
pip install -r requirements.txt
python app.py
```

## Lancement avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

## Image publiée (GitHub Packages)

À chaque push sur `main`, la GitHub Action construit l'image, la scanne avec **Trivy** puis la publie :

```bash
docker pull ghcr.io/yazzix78/ue19-lab-05:latest
docker run --rm ghcr.io/yazzix78/ue19-lab-05:latest
```

## Exemple de sortie

```
Pourquoi les plongeurs plongent-ils toujours en arrière et jamais en avant ?
... Parce que sinon ils tombent dans le bateau.
```
