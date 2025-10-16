import streamlit as st
from google import genai

st.set_page_config(page_title="Gemini Text Demo", page_icon="✨")

st.title("✨ Gemini Text Demo")
st.caption("Repo: leitexper1/gemini-text-demo")

# 1) clé API : on prend d'abord st.secrets, sinon un champ protégé
api_key = st.secrets.get("GEMINI_API_KEY", "")
api_key = api_key or st.text_input("GEMINI_API_KEY", type="password", placeholder="Collez votre clé Gemini")

prompt = st.text_area("Votre prompt", "Écris un haïku sur la pluie.")
model = st.selectbox("Modèle", ["gemini-2.5-flash", "gemini-2.5-pro"], index=0)

if st.button("Générer"):
    if not api_key:
        st.warning("Veuillez fournir une clé API.")
        st.stop()
    with st.spinner("Génération en cours..."):
        client = genai.Client(api_key=api_key)
        resp = client.models.generate_content(model=model, contents=prompt)
    st.subheader("Réponse")
    st.write(resp.text)
