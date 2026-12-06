# Image de base
FROM python:3.12-slim

WORKDIR /usr/src/app

# Installation des librairies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source dans l'image
COPY app.py ./

# Le conteneur ne tourne pas en root
RUN useradd --create-home appuser
USER appuser

# Commande exécutée dans le conteneur
CMD ["python", "./app.py"]
