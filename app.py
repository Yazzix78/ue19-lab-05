"""Affiche une blague aléatoire grâce à l'API publique JokeAPI (https://v2.jokeapi.dev)."""
import sys

import requests

API_URL = "https://v2.jokeapi.dev/joke/Any"
PARAMS = {
    "lang": "fr",                                   # blagues en français
    "blacklistFlags": "nsfw,religious,political,racist,sexist,explicit",
}


def get_joke() -> dict:
    """Interroge l'API et renvoie la réponse JSON."""
    response = requests.get(API_URL, params=PARAMS, timeout=10)
    response.raise_for_status()
    return response.json()


def format_joke(data: dict) -> str:
    """Transforme la réponse de l'API en texte lisible."""
    if data.get("error"):
        return "Erreur de l'API : " + data.get("message", "inconnue")
    if data.get("type") == "twopart":
        return f"{data['setup']}\n... {data['delivery']}"
    return data.get("joke", "Pas de blague trouvée.")


def main() -> int:
    try:
        print(format_joke(get_joke()))
    except requests.RequestException as exc:
        print(f"Impossible de contacter l'API : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
