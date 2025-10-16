import argparse
import os
from google import genai
from dotenv import load_dotenv

def generate(prompt: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Définis la variable d'environnement GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return resp.text

if __name__ == "__main__":
    load_dotenv()
    parser = argparse.ArgumentParser(description="Demo Gemini texte")
    parser.add_argument("-p", "--prompt", help="Texte à envoyer au modèle")
    args = parser.parse_args()
    prompt = args.prompt or input("👉 Entrez votre prompt : ")
    print("\n=== Réponse ===\n")
    print(generate(prompt))
