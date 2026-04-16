import tempfile
import os
from pathlib import Path
from markitdown import MarkItDown


def converter_para_markdown(conteudo: bytes, nome_arquivo: str) -> str:
    """
    Converte o conteúdo de um arquivo para Markdown usando MarkItDown.
    Retorna o texto em Markdown ou lança uma exceção em caso de erro.
    """
    extensao = Path(nome_arquivo).suffix
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=extensao) as tmp:
            tmp.write(conteudo)
            tmp_path = tmp.name

        md = MarkItDown()
        resultado = md.convert(tmp_path)
        return resultado.text_content
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)
