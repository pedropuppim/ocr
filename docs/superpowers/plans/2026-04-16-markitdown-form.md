# MarkItDown Form Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Streamlit app local que converte arquivos (PDF, DOCX, XLSX, PPTX, imagens, HTML, CSV, JSON, XML, ZIP, áudio) para Markdown usando MarkItDown, com exibição renderizada e download do `.md`.

**Architecture:** App de página única em `app.py`. O usuário faz upload de um arquivo, o app salva em disco temporariamente (necessário para o MarkItDown detectar o tipo pela extensão), converte para Markdown, exibe renderizado e oferece download.

**Tech Stack:** Python 3.10+, Streamlit, markitdown[all]

---

## File Map

| Arquivo | Responsabilidade |
|---------|-----------------|
| `app.py` | App Streamlit completo — upload, conversão, exibição, download |
| `requirements.txt` | Dependências: streamlit, markitdown[all] |
| `.gitignore` | Ignorar `__pycache__`, `.venv`, arquivos temporários |

---

### Task 1: Scaffolding — requirements.txt e .gitignore

**Files:**
- Create: `requirements.txt`
- Create: `.gitignore`

- [ ] **Step 1: Criar requirements.txt**

```
streamlit
markitdown[all]
```

- [ ] **Step 2: Criar .gitignore**

```
__pycache__/
*.py[cod]
.venv/
venv/
*.egg-info/
.env
*.tmp
*.temp
```

- [ ] **Step 3: Criar e ativar ambiente virtual, instalar dependências**

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Verificar que não houve erros de instalação. O `markitdown[all]` pode ser pesado — aguardar conclusão.

- [ ] **Step 4: Commit**

```bash
git add requirements.txt .gitignore
git commit -m "chore: add requirements and gitignore"
```

---

### Task 2: App Streamlit — estrutura base e upload

**Files:**
- Create: `app.py`

- [ ] **Step 1: Criar app.py com estrutura base e file uploader**

```python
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
```

- [ ] **Step 2: Executar o app e verificar que a tela de upload abre sem erros**

```bash
streamlit run app.py
```

Abrir `http://localhost:8501` no browser. Deve aparecer o título, o caption com os formatos e o widget de upload. Fechar com `Ctrl+C`.

- [ ] **Step 3: Commit**

```bash
git add app.py
git commit -m "feat: add streamlit base structure and file uploader"
```

---

### Task 3: Lógica de conversão e exibição do resultado

**Files:**
- Modify: `app.py`

- [ ] **Step 1: Adicionar a lógica de conversão após o file uploader**

Adicionar ao final de `app.py`, após o bloco do `st.file_uploader`:

```python
if arquivo is not None:
    extensao = Path(arquivo.name).suffix  # ex: ".pdf", ".docx"

    with st.spinner("Convertendo arquivo para Markdown..."):
        tmp_path = None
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
```

- [ ] **Step 2: Testar com um arquivo PDF**

```bash
streamlit run app.py
```

1. Abrir `http://localhost:8501`
2. Fazer upload de qualquer PDF disponível
3. Verificar que o spinner aparece durante a conversão
4. Verificar que o Markdown renderizado aparece após a conversão
5. Verificar que o expander "Ver Markdown raw" mostra o texto bruto
6. Clicar em "Baixar arquivo .md" e verificar que o download ocorre com o nome correto

- [ ] **Step 3: Testar com um arquivo DOCX**

Repetir o teste acima com um arquivo `.docx`. Verificar que o conteúdo do documento aparece no Markdown gerado.

- [ ] **Step 4: Testar tratamento de erro**

Renomear um arquivo `.txt` qualquer com extensão `.pdf` (arquivo corrompido) e fazer upload. Verificar que aparece a mensagem de erro em português sem travar o app.

- [ ] **Step 5: Commit**

```bash
git add app.py
git commit -m "feat: add conversion logic, result display, and download button"
```

---

### Task 4: Polimento da interface

**Files:**
- Modify: `app.py`

- [ ] **Step 1: Adicionar separador visual e instruções de uso**

Logo após o `st.caption(...)` e antes do `st.file_uploader(...)`, adicionar:

```python
st.markdown("---")
st.markdown(
    """
    **Como usar:**
    1. Selecione um arquivo clicando no botão abaixo ou arrastando para a área de upload
    2. Aguarde a conversão
    3. Veja o resultado renderizado e baixe o arquivo `.md`
    """
)
```

- [ ] **Step 2: Verificar visual final no browser**

```bash
streamlit run app.py
```

Verificar que:
- As instruções aparecem acima do uploader
- O separador visual está presente
- O fluxo completo continua funcionando (upload → conversão → exibição → download)

- [ ] **Step 3: Commit final**

```bash
git add app.py
git commit -m "feat: add usage instructions and visual polish"
```

---

## Self-Review

### Cobertura da spec

| Requisito da spec | Tarefa |
|-------------------|--------|
| App Streamlit local | Task 2 |
| Suporte a todos os formatos MarkItDown | Task 2 (FORMATOS_SUPORTADOS) |
| Salvar temp com extensão correta | Task 3 (NamedTemporaryFile com suffix) |
| Exibir Markdown renderizado | Task 3 (st.markdown) |
| Expander com Markdown raw | Task 3 (st.expander + st.code) |
| Botão de download do .md | Task 3 (st.download_button) |
| Tratamento de erros com st.error() | Task 3 (try/except) |
| Limpeza do arquivo temp | Task 3 (finally + os.remove) |
| Interface em português | Tasks 2, 3, 4 |

Todos os requisitos cobertos.
