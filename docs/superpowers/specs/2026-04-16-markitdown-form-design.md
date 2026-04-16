# Design: Conversor de Arquivos para Markdown

**Data:** 2026-04-16
**Status:** Aprovado

## Visão Geral

App Streamlit local que recebe um arquivo (PDF, DOCX, XLSX, PPTX, imagens, HTML, CSV, JSON, XML, ZIP, áudio, etc.) e converte para Markdown usando a biblioteca [MarkItDown](https://github.com/microsoft/markitdown). O resultado é exibido na tela renderizado e disponibilizado para download como arquivo `.md`.

## Estrutura de Arquivos

```
teste-ocr/
├── app.py              # App Streamlit principal (arquivo único)
├── requirements.txt    # Dependências Python
└── .gitignore
```

## Fluxo de Uso

1. Usuário executa `streamlit run app.py`
2. Interface exibe um seletor de arquivo (`st.file_uploader`)
3. Usuário faz upload de um arquivo suportado
4. App salva o arquivo temporariamente em disco com extensão correta
5. MarkItDown converte o arquivo para Markdown
6. App exibe o Markdown renderizado (`st.markdown()`)
7. Usuário pode ver o Markdown raw (expander) e/ou baixar o `.md`
8. Arquivo temporário é deletado após a conversão (`try/finally`)

## Interface

- **Idioma:** Português
- **Título:** "Conversor de Arquivos para Markdown"
- **Subtítulo:** lista dos formatos suportados
- **Componentes:**
  - `st.file_uploader` — aceita todos os formatos suportados pelo MarkItDown
  - `st.markdown()` — exibe o resultado renderizado
  - `st.expander` — mostra o Markdown raw para quem quiser copiar/editar
  - `st.download_button` — baixa o arquivo `.md` com o mesmo nome do original

## Dependências

```
streamlit
markitdown[all]
```

`markitdown[all]` instala todos os extras necessários para suporte completo a PDF, DOCX, XLSX, PPTX, imagens, áudio (transcrição), HTML, CSV, JSON, XML e ZIP.

## Tratamento de Erros

- **Formato não suportado / falha na conversão:** captura a exceção e exibe `st.error()` com mensagem amigável em português
- **Arquivo corrompido:** mesmo tratamento — exceção capturada, mensagem exibida, app continua funcional
- **Limpeza:** arquivo temporário sempre deletado via `try/finally`, mesmo em caso de erro

## Decisões de Design

- **Arquivo único (`app.py`):** projeto local e simples, sem necessidade de modularização
- **`tempfile.NamedTemporaryFile`:** MarkItDown requer caminho de arquivo em disco e usa a extensão para determinar o tipo — salvar com `suffix=.<ext>` garante a detecção correta
- **Sem `st.session_state`:** o Streamlit reexecuta o script a cada interação; estado de sessão não é necessário para este fluxo
- **`markitdown[all]`:** instala todos os extras para suporte máximo de formatos sem configuração adicional
