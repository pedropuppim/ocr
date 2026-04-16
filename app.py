import streamlit as st
import tempfile
import os
from pathlib import Path
from markitdown import MarkItDown

FORMATOS_SUPORTADOS = [
    "pdf", "docx", "doc", "xlsx", "xls", "pptx", "ppt",
    "png", "jpg", "jpeg", "gif", "bmp", "webp",
    "html", "htm", "csv", "json", "xml", "zip",
    "mp3", "wav", "m4a", "ogg",
    "txt", "md", "rst",
]

st.set_page_config(
    page_title="Conversor de Arquivos para Markdown",
    page_icon="📄",
    layout="wide",
)

st.title("📄 Conversor de Arquivos para Markdown")
st.caption(
    "Formatos suportados: " + ", ".join(f".{f}" for f in FORMATOS_SUPORTADOS)
)

arquivo = st.file_uploader(
    "Selecione um arquivo para converter",
    type=FORMATOS_SUPORTADOS,
    help="Faça upload de qualquer arquivo suportado pelo MarkItDown",
)
