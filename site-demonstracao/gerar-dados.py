#!/usr/bin/env python3
"""Gera dados.js a partir do catálogo principal do repositório.

Uso, a partir desta pasta:
    python3 gerar-dados.py

A fonte é ../modelos/catalogo.json. Não edite dados.js na mão.
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "modelos" / "catalogo.json"
TARGET = HERE / "dados.js"
FIELDS = (
    "id",
    "arquivo",
    "segmento",
    "estrutura",
    "publico",
    "acao_principal",
    "resumo",
    "forca_da_combinacao",
)


def main() -> None:
    catalog = json.loads(SOURCE.read_text(encoding="utf-8"))
    models = [{field: model[field] for field in FIELDS} for model in catalog["modelos"]]
    if len(models) != 640:
        raise SystemExit(f"Catálogo fora do esperado: {len(models)} modelos, não 640.")

    payload = {
        "conta": catalog["conta"],
        "total": catalog["total"],
        "modelos": models,
    }
    text = (
        "// Arquivo gerado por gerar-dados.py a partir de ../modelos/catalogo.json.\n"
        "// Não edite na mão. Para atualizar, rode: python3 gerar-dados.py\n"
        "window.CATALOGO_MODELOS = "
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    TARGET.write_text(text, encoding="utf-8")
    print(f"dados.js gerado com {len(models)} modelos.")


if __name__ == "__main__":
    main()
