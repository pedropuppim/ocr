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

st.markdown("---")
st.markdown(
    """
    **Como usar:**
    1. Selecione um arquivo clicando no botão abaixo ou arrastando para a área de upload
    2. Aguarde a conversão
    3. Veja o resultado renderizado e baixe o arquivo `.md`
    """
)

arquivo = st.file_uploader(
    "Selecione um arquivo para converter",
    type=FORMATOS_SUPORTADOS,
    help="Faça upload de qualquer arquivo suportado pelo MarkItDown",
)

if arquivo is not None:
    extensao = Path(arquivo.name).suffix  # ex: ".pdf", ".docx"

    with st.spinner("Convertendo arquivo para Markdown..."):
        tmp_path = None
        markdown_text = None
        try:
            # MarkItDown precisa de um arquivo em disco com a extensão correta
            with tempfile.NamedTemporaryFile(
                delete=False, suffix=extensao
            ) as tmp:
                tmp.write(arquivo.read())
                tmp_path = tmp.name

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
