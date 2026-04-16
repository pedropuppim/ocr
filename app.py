import streamlit as st
from pathlib import Path
from converter import converter_para_markdown

FORMATOS_SUPORTADOS = [
    "pdf", "docx", "doc", "xlsx", "xls", "pptx", "ppt",
    "html", "htm", "csv", "json", "xml", "zip",
    "mp3", "wav", "m4a", "ogg",
    "txt", "md", "rst",
]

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
    with st.spinner("Convertendo arquivo para Markdown..."):
        markdown_text = None
        try:
            markdown_text = converter_para_markdown(arquivo.read(), arquivo.name)
        except Exception as e:
            st.error(f"Erro ao converter o arquivo: {e}")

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
