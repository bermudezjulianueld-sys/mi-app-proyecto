import streamlit as st
import PyPDF2

st.title("📄 Generador de Preguntas desde Documentos")

archivo = st.file_uploader("Sube tu documento (TXT o PDF)", type=["txt", "pdf"])

def extraer_texto_pdf(file):
    lector = PyPDF2.PdfReader(file)
    texto = ""
    for pagina in lector.pages:
        texto += pagina.extract_text() + "\n"
    return texto

def generar_preguntas(texto):
    preguntas = []
    oraciones = texto.split(".")

    for oracion in oraciones:
        oracion = oracion.strip()
        if len(oracion) > 10:
            preguntas.append(f"¿Qué significa: '{oracion}'?")
            preguntas.append(f"¿Por qué es importante: '{oracion}'?")

    return preguntas

if archivo is not None:

    if archivo.name.endswith(".pdf"):
        texto = extraer_texto_pdf(archivo)
    else:
        texto = archivo.read().decode("utf-8")

    st.subheader("📌 Contenido del documento")
    st.write(texto)

    if st.button("Generar preguntas"):
        preguntas = generar_preguntas(texto)

        st.subheader("🧠 Preguntas generadas")
        for p in preguntas:
            st.write("• " + p)