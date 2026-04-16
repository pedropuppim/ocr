import streamlit as st
import tempfile
import os
from pathlib import Path
from markitdown import MarkItDown
from PIL import Image
import pytesseract

FORMATOS_SUPORTADOS = [
    "pdf", "docx", "doc", "xlsx", "xls", "pptx", "ppt",
    "png", "jpg", "jpeg", "gif", "bmp", "webp",
    "html", "htm", "csv", "json", "xml", "zip",
    "mp3", "wav", "m4a", "ogg",
    "txt", "md", "rst",
]

FORMATOS_IMAGEM = {"png", "jpg", "jpeg", "gif", "bmp", "webp"}

st.set_page_config(
    page_title="Athenas OCR",
    page_icon="📄",
    layout="wide",
)

st.title("Athenas OCR")

arquivo = st.file_uploader(
    "Arraste e solte o arquivo aqui ou clique para selecionar",
    type=FORMATOS_SUPORTADOS,
    label_visibility="visible",
)

if arquivo is not None:
    extensao = Path(arquivo.name).suffix  # ex: ".pdf", ".docx"

    with st.spinner("Convertendo arquivo para Markdown..."):
        tmp_path = None
        markdown_text = None
        try:
            with tempfile.NamedTemporaryFile(
                delete=False, suffix=extensao
            ) as tmp:
                tmp.write(arquivo.read())
                tmp_path = tmp.name

            ext = extensao.lstrip(".").lower()
            if ext in FORMATOS_IMAGEM:
                texto = pytesseract.image_to_string(
                    Image.open(tmp_path), lang="por+eng"
                )
                markdown_text = texto.strip() or None
            else:
                md = MarkItDown()
                resultado = md.convert(tmp_path)
                markdown_text = resultado.text_content

        except Exception as e:
            st.error(f"Erro ao converter o arquivo: {e}")
            markdown_text = None

        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)

    if markdown_text:
        st.success("Arquivo convertido com sucesso!")

        # Exibição renderizada
        st.subheader("Resultado")
        st.markdown(markdown_text)

        # Markdown raw em expander
        with st.expander("Ver Markdown raw"):
            st.code(markdown_text, language="markdown")

        # Botão de download
        nome_saida = Path(arquivo.name).stem + ".md"
        st.download_button(
            label="⬇️ Baixar arquivo .md",
            data=markdown_text.encode("utf-8"),
            file_name=nome_saida,
            mime="text/markdown",
        )
