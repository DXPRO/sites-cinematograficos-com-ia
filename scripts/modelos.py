#!/usr/bin/env python3
"""Busca, mostra e valida os modelos do catálogo.

Exemplos:
  python3 scripts/modelos.py contar
  python3 scripts/modelos.py buscar barbearia
  python3 scripts/modelos.py buscar pizzaria vitrine --forte
  python3 scripts/modelos.py mostrar BAR-02
  python3 scripts/modelos.py prompt BAR-02
  python3 scripts/modelos.py validar
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_FILE = ROOT / "modelos" / "catalogo.json"
BASE_FILE = ROOT / "dados" / "catalogo-base.json"

REQUIRED_HEADINGS = [
    "## Para quem este modelo serve",
    "## Roteiro em cinco cenas",
    "## Estrutura da página",
    "## Direção visual",
    "## Movimento e interação",
    "## Mídia necessária",
    "## Celular, acessibilidade e velocidade",
    "## Régua de qualidade antes de dizer pronto",
    "## Cuidado com a promessa",
    "## Prompt completo para colar na sua IA",
    "## Checklist de aceite",
]


def normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    plain = "".join(char for char in decomposed if not unicodedata.combining(char))
    return plain.lower()


def load_catalog() -> dict:
    if not CATALOG_FILE.exists():
        raise SystemExit("Catálogo não encontrado. Rode: python3 scripts/gerar_catalogo.py")
    return json.loads(CATALOG_FILE.read_text(encoding="utf-8"))


def find_model(model_id: str) -> dict:
    wanted = model_id.strip().upper()
    for model in load_catalog()["modelos"]:
        if model["id"] == wanted:
            return model
    raise SystemExit(f"Modelo não encontrado: {model_id}. Exemplo de código válido: BAR-02")


def command_count(_args: argparse.Namespace) -> int:
    catalog = load_catalog()
    counts: dict[str, int] = {}
    for model in catalog["modelos"]:
        counts[model["forca_da_combinacao"]] = counts.get(model["forca_da_combinacao"], 0) + 1
    print(catalog["conta"])
    print(f"Total no catálogo: {catalog['total']}")
    for label in ("forte", "possível", "experimental"):
        print(f"{label}: {counts.get(label, 0)}")
    return 0


def command_search(args: argparse.Namespace) -> int:
    terms = [normalize(term) for term in args.termos]
    results = []
    for model in load_catalog()["modelos"]:
        haystack = normalize(
            " ".join(
                str(model.get(key, ""))
                for key in (
                    "id",
                    "segmento",
                    "estrutura",
                    "publico",
                    "acao_principal",
                    "resumo",
                    "forca_da_combinacao",
                )
            )
        )
        if all(term in haystack for term in terms):
            if args.forte and model["forca_da_combinacao"] != "forte":
                continue
            results.append(model)

    order = {"forte": 0, "possível": 1, "experimental": 2}
    results.sort(key=lambda item: (order.get(item["forca_da_combinacao"], 9), item["id"]))
    if not results:
        print("Nenhum modelo encontrado. Tente o nome do segmento, como barbearia, pizzaria ou hotel.")
        return 1
    for model in results[: args.limite]:
        print(
            f"{model['id']} | {model['segmento']} | {model['estrutura']} | "
            f"{model['forca_da_combinacao']} | {model['arquivo']}"
        )
    if len(results) > args.limite:
        print(f"Mostrando {args.limite} de {len(results)}. Use --limite para ver mais.")
    return 0


def command_show(args: argparse.Namespace) -> int:
    model = find_model(args.codigo)
    print((ROOT / model["arquivo"]).read_text(encoding="utf-8"))
    return 0


def command_prompt(args: argparse.Namespace) -> int:
    model = find_model(args.codigo)
    text = (ROOT / model["arquivo"]).read_text(encoding="utf-8")
    match = re.search(r"```text\n(.*?)\n```", text, flags=re.DOTALL)
    if not match:
        raise SystemExit(f"Prompt não encontrado em {model['arquivo']}")
    print(match.group(1))
    return 0


def validate() -> list[str]:
    errors: list[str] = []
    base = json.loads(BASE_FILE.read_text(encoding="utf-8"))
    catalog = load_catalog()
    models = catalog.get("modelos", [])

    if len(base.get("segmentos", [])) != 40:
        errors.append(f"Esperados 40 segmentos, encontrados {len(base.get('segmentos', []))}.")
    if len(base.get("estruturas", [])) != 16:
        errors.append(f"Esperadas 16 estruturas, encontradas {len(base.get('estruturas', []))}.")
    if catalog.get("total") != 640 or len(models) != 640:
        errors.append(f"Esperados 640 modelos, encontrados {len(models)}.")

    ids = [model.get("id") for model in models]
    if len(set(ids)) != len(ids):
        errors.append("Existem códigos de modelo duplicados.")
    files = [model.get("arquivo") for model in models]
    if len(set(files)) != len(files):
        errors.append("Existem arquivos de modelo duplicados.")

    pairs = {(model.get("segmento_slug"), model.get("estrutura_slug")) for model in models}
    if len(pairs) != 640:
        errors.append(f"Esperadas 640 combinações únicas, encontradas {len(pairs)}.")

    for model in models:
        path = ROOT / model["arquivo"]
        if not path.exists():
            errors.append(f"Arquivo ausente: {model['arquivo']}")
            continue
        text = path.read_text(encoding="utf-8")
        if f"# {model['id']}:" not in text:
            errors.append(f"Título com código ausente: {model['arquivo']}")
        for heading in REQUIRED_HEADINGS:
            if heading not in text:
                errors.append(f"Seção ausente em {model['arquivo']}: {heading}")
        if "```text" not in text or "[NOME REAL DO NEGÓCIO]" not in text:
            errors.append(f"Prompt completo ausente: {model['arquivo']}")
        for phrase in (
            "360, 390, 768 e 1280",
            "4,5 para 1",
            "100 em Performance, Acessibilidade, Boas práticas e SEO",
            "Testadores persona",
            "Fundação e evidência",
        ):
            if phrase not in text:
                errors.append(f"Régua de qualidade incompleta em {model['arquivo']}: {phrase}")
        if "\u2014" in text or "\u2013" in text:
            errors.append(f"Travessão encontrado: {model['arquivo']}")

    index = ROOT / "modelos" / "INDICE.md"
    if not index.exists():
        errors.append("Índice ausente: modelos/INDICE.md")
    else:
        index_text = index.read_text(encoding="utf-8")
        for model in models:
            filename = Path(model["arquivo"]).name
            if f"]({filename})" not in index_text:
                errors.append(f"Modelo fora do índice: {model['id']}")

    return errors


def command_validate(_args: argparse.Namespace) -> int:
    errors = validate()
    if errors:
        print("Validação reprovada:")
        for error in errors[:50]:
            print(f"- {error}")
        if len(errors) > 50:
            print(f"- E mais {len(errors) - 50} erros.")
        return 1
    print("Validação aprovada: 40 segmentos x 16 estruturas = 640 receitas completas, únicas e indexadas.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Busca e valida os 640 modelos do catálogo.")
    subparsers = parser.add_subparsers(dest="comando", required=True)

    count = subparsers.add_parser("contar", help="Mostra a conta e a força das combinações.")
    count.set_defaults(func=command_count)

    search = subparsers.add_parser("buscar", help="Busca por segmento, estrutura ou objetivo.")
    search.add_argument("termos", nargs="+", help="Palavras da busca, por exemplo: pizzaria vitrine")
    search.add_argument("--forte", action="store_true", help="Mostra somente combinações fortes.")
    search.add_argument("--limite", type=int, default=30, help="Quantidade máxima de resultados.")
    search.set_defaults(func=command_search)

    show = subparsers.add_parser("mostrar", help="Mostra a receita completa de um modelo.")
    show.add_argument("codigo", help="Código do modelo, por exemplo BAR-02.")
    show.set_defaults(func=command_show)

    prompt = subparsers.add_parser("prompt", help="Mostra somente o prompt pronto para colar na IA.")
    prompt.add_argument("codigo", help="Código do modelo, por exemplo BAR-02.")
    prompt.set_defaults(func=command_prompt)

    validate_parser = subparsers.add_parser("validar", help="Confere contagem, unicidade, seções e índice.")
    validate_parser.set_defaults(func=command_validate)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
