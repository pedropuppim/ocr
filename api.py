from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import PlainTextResponse
from converter import converter_para_markdown

app = FastAPI(title="Athenas OCR API")


@app.post("/converter", response_class=PlainTextResponse)
async def converter(arquivo: UploadFile):
    conteudo = await arquivo.read()
    try:
        markdown = converter_para_markdown(conteudo, arquivo.filename)
    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))
    return markdown
