#!/usr/bin/env python3
"""Prepara a pasta publicacao com CSS e JavaScript minificados.

A fonte continua legível em index.html, estilos.css e app.js.
A pasta publicacao é a que sobe para a hospedagem.
"""

import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SAIDA = RAIZ / "publicacao"


def minificar_css(texto):
    texto = re.sub(r"/\*.*?\*/", "", texto, flags=re.S)
    texto = re.sub(r"\s+", " ", texto)
    texto = re.sub(r"\s*([{}:;,>])\s*", r"\1", texto)
    texto = texto.replace(";}", "}")
    return texto.strip()


def minificar_js(texto):
    # O JavaScript deste site não usa comentários de linha nem regex com
    # barras, então a minificação segura aqui é só de espaços e comentários
    # de bloco. Se isso mudar, troque por uma ferramenta dedicada.
    texto = re.sub(r"/\*.*?\*/", "", texto, flags=re.S)
    linhas = [linha.strip() for linha in texto.splitlines()]
    texto = "\n".join(linha for linha in linhas if linha)
    texto = re.sub(r"\n\s*", "\n", texto)
    return texto.strip()


def main():
    if SAIDA.exists():
        shutil.rmtree(SAIDA)
    SAIDA.mkdir(parents=True)

    css = minificar_css((RAIZ / "estilos.css").read_text())
    html = (RAIZ / "index.html").read_text()
    # CSS embutido na publicação: uma requisição a menos bloqueando a
    # primeira pintura. A fonte continua em estilos.css.
    html = html.replace('<link rel="stylesheet" href="estilos.css">', "<style>" + css + "</style>")
    (SAIDA / "index.html").write_text(html, encoding="utf-8")
    (SAIDA / "estilos.css").write_text(css, encoding="utf-8")
    (SAIDA / "app.js").write_text(minificar_js((RAIZ / "app.js").read_text()), encoding="utf-8")
    dados = (RAIZ / "dados.js").read_text()
    dados = "\n".join(linha for linha in dados.splitlines() if not linha.startswith("//"))
    (SAIDA / "dados.js").write_text(dados.strip(), encoding="utf-8")

    for arquivo in sorted(SAIDA.rglob("*")):
        if arquivo.is_file():
            print(arquivo.relative_to(SAIDA), arquivo.stat().st_size)


if __name__ == "__main__":
    main()
