import os
from dotenv import load_dotenv
from google import genai

# Charger la clé API depuis .env
load_dotenv()

# Initialiser le client (il lit automatiquement GEMINI_API_KEY)
client = genai.Client()

# Exemple de texte (prompt)
prompt = """
Tu es un physicien et électronicien brillant. 
Explique de manière claire et simple le fonctionnement d’un transformateur électrique, 
et donne un exemple d’application pratique dans la vie quotidienne.
"""

# Envoyer la requête à Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",  # rapide et gratuit pour les tests
    contents=prompt
)

# Afficher la réponse du modèle
print("=== Réponse de Gemini ===")
print(response.text)
