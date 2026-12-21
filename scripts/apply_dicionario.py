"""Aplica e valida overlays de dicionário de dados sobre as páginas Markdown do esquema.

Lê `schema/schema.json` (somente leitura; nunca é alterado) e mescla todos os
arquivos `schema/dicionario/*.json` em ordem alfabética.

Modos:
  --check   Valida contrato, chaves existentes em schema.json, enum `fonte`,
            descrições não vazias e ausência de tabelas duplicadas entre arquivos.
            Não grava nenhum arquivo. Sai com código 1 em caso de erro.
  --stats   Exibe cobertura (tabelas/colunas cobertas e contagem por fonte).
            Não grava nenhum arquivo.
  (padrão)  Valida e regenera apenas as páginas Markdown enriquecidas em
            `schema/tables/<grupo>/<tabela>.md` para as tabelas presentes nos overlays.

Contrato de cada arquivo `schema/dicionario/*.json` (UTF-8):
  {
    "schema_version": "6.0.2",
    "tabelas": {
      "<nome_tabela>": {
        "descricao": "Resumo curto em português.",
        "fonte": "oficial_bridge_8.7.5 | nota_campo_pec_6.0.2 | inferida",
        "colunas": {
          "<nome_coluna>": {
            "descricao": "O que a coluna guarda.",
            "fonte": "oficial_bridge_8.7.5 | nota_campo_pec_6.0.2 | inferida",
            "valores": "opcional: códigos/sentinelas conhecidos"
          }
        }
      }
    }
  }
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SCHEMA = ROOT / "schema" / "schema.json"
DEFAULT_DICT_DIR = ROOT / "schema" / "dicionario"
DEFAULT_TABLES_DIR = ROOT / "schema" / "tables"

FONTES_VALIDAS = (
    "oficial_bridge_8.7.5",
    "nota_campo_pec_6.0.2",
    "inferida",
)

FONTE_BADGE = {
    "oficial_bridge_8.7.5": "oficial",
    "nota_campo_pec_6.0.2": "campo",
    "inferida": "inferida",
}

FONTE_LEGENDA = (
    "Legenda de `Fonte`: "
    "`oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · "
    "`campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · "
    "`inferida` = descrição inferida pelo nome, tipo ou uso no esquema."
)


def _no_dup_pairs_hook(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Constrói dict rejeitando chaves JSON duplicadas no mesmo objeto."""
    obj: dict[str, object] = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"chave JSON duplicada no mesmo objeto: {key!r}")
        obj[key] = value
    return obj


def _esc_cell(text: str) -> str:
    """Escapa texto para uso seguro dentro de célula de tabela Markdown."""
    cleaned = text.strip().replace("\r\n", "\n").replace("\r", "\n")
    cleaned = cleaned.replace("|", "\\|").replace("\n", "<br>")
    return cleaned


def load_schema(schema_path: Path) -> list[dict]:
    """Carrega schema.json como lista de definições de tabelas."""
    data = json.loads(schema_path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, list):
        raise ValueError(f"{schema_path}: esperado array JSON na raiz.")
    return data


def load_and_validate_overlays(
    schema_list: list[dict],
    dict_dir: Path,
) -> tuple[dict[str, dict], list[str], list[Path]]:
    """Lê e valida todos os arquivos *.json de dict_dir contra schema_list.

    Retorna (merged_tabelas, erros, arquivos_lidos).
    """
    errors: list[str] = []
    merged: dict[str, dict] = {}
    seen_in_file: dict[str, str] = {}

    schema_map = {t["nome"]: t for t in schema_list}
    schema_cols = {t["nome"]: {c["nome"] for c in t["colunas"]} for t in schema_list}

    if not dict_dir.exists():
        return merged, errors, []
    if not dict_dir.is_dir():
        return merged, [f"diretório de dicionário inválido: {dict_dir}"], []

    files = sorted(dict_dir.glob("*.json"))
    for path in files:
        label = path.name
        try:
            raw = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=_no_dup_pairs_hook)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
            errors.append(f"{label}: JSON inválido ({exc})")
            continue

        if not isinstance(raw, dict):
            errors.append(f"{label}: raiz do JSON deve ser um objeto.")
            continue

        if "schema_version" in raw:
            ver = raw["schema_version"]
            if not isinstance(ver, str) or not ver.strip():
                errors.append(f"{label}: 'schema_version' deve ser uma string não vazia.")

        tabelas = raw.get("tabelas")
        if not isinstance(tabelas, dict):
            errors.append(f"{label}: campo obrigatório 'tabelas' deve ser um objeto.")
            continue

        for tname, tentry in tabelas.items():
            if tname in seen_in_file:
                errors.append(
                    f"{label}: tabela '{tname}' duplicada (já definida em {seen_in_file[tname]})."
                )
                continue
            seen_in_file[tname] = label

            if tname not in schema_map:
                errors.append(f"{label}: tabela '{tname}' não existe em schema.json.")
                continue

            if not isinstance(tentry, dict):
                errors.append(f"{label} [{tname}]: entrada da tabela deve ser um objeto.")
                continue

            tdesc = tentry.get("descricao")
            if not isinstance(tdesc, str) or not tdesc.strip():
                errors.append(f"{label} [{tname}]: 'descricao' da tabela ausente ou vazia.")

            tfonte = tentry.get("fonte")
            if tfonte not in FONTES_VALIDAS:
                errors.append(
                    f"{label} [{tname}]: 'fonte' inválida ({tfonte!r}); "
                    f"esperado um de {', '.join(FONTES_VALIDAS)}."
                )

            colunas = tentry.get("colunas")
            if not isinstance(colunas, dict):
                errors.append(f"{label} [{tname}]: campo obrigatório 'colunas' deve ser um objeto.")
                continue

            valid_cols = schema_cols[tname]
            clean_cols: dict[str, dict] = {}
            for cname, centry in colunas.items():
                if cname not in valid_cols:
                    errors.append(f"{label} [{tname}.{cname}]: coluna não existe em schema.json.")
                    continue
                if not isinstance(centry, dict):
                    errors.append(f"{label} [{tname}.{cname}]: entrada da coluna deve ser um objeto.")
                    continue

                cdesc = centry.get("descricao")
                if not isinstance(cdesc, str) or not cdesc.strip():
                    errors.append(f"{label} [{tname}.{cname}]: 'descricao' ausente ou vazia.")

                cfonte = centry.get("fonte")
                if cfonte not in FONTES_VALIDAS:
                    errors.append(
                        f"{label} [{tname}.{cname}]: 'fonte' inválida ({cfonte!r}); "
                        f"esperado um de {', '.join(FONTES_VALIDAS)}."
                    )

                valores = centry.get("valores")
                if valores is not None and not isinstance(valores, str):
                    errors.append(f"{label} [{tname}.{cname}]: 'valores' deve ser string.")
                    valores = None

                clean_cols[cname] = {
                    "descricao": cdesc.strip() if isinstance(cdesc, str) else "",
                    "fonte": cfonte if cfonte in FONTES_VALIDAS else "",
                    "valores": valores.strip() if isinstance(valores, str) else "",
                }

            merged[tname] = {
                "descricao": tdesc.strip() if isinstance(tdesc, str) else "",
                "fonte": tfonte if tfonte in FONTES_VALIDAS else "",
                "colunas": clean_cols,
            }

    return merged, errors, files


def render_enriched_markdown(
    table: dict,
    overlay: dict,
    refs: dict[str, list[str]],
) -> str:
    """Renderiza página Markdown enriquecida preservando toda a estrutura de extract_schema.py."""
    pk = set(table["pk"])
    fkcols = {c: f"FK → {fk['ref_tabela']}" for fk in table["fk"] for c in fk["colunas"]}
    tfonte = overlay["fonte"]
    tbadge = FONTE_BADGE.get(tfonte, tfonte)
    summary_lines = overlay["descricao"].replace("\r\n", "\n").replace("\r", "\n").split("\n")
    col_overlays: dict[str, dict] = overlay["colunas"]

    lines = [
        f"# {table['nome']}",
        "",
        f"Tipo: {table['tipo']}  ",
        f"Grupo: {table['grupo']}  ",
        f"Colunas: {len(table['colunas'])}  ",
        f"Fonte: `{tbadge}` (`{tfonte}`)",
        "",
    ]
    for sline in summary_lines:
        lines.append(f"> {sline}" if sline.strip() else ">")
    lines.extend([
        "",
        "| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |",
        "|--:|---|---|:-:|---|---|---|---|",
    ])

    for c in table["colunas"]:
        key = "PK" if c["nome"] in pk else fkcols.get(c["nome"], "")
        co = col_overlays.get(c["nome"])
        if co:
            desc_cell = _esc_cell(co["descricao"])
            val_cell = _esc_cell(co["valores"]) if co["valores"] else ""
            fonte_cell = f"`{FONTE_BADGE.get(co['fonte'], co['fonte'])}`"
        else:
            desc_cell = ""
            val_cell = ""
            fonte_cell = ""
        lines.append(
            f"| {c['n']} | `{c['nome']}` | `{c['tipo']}` | "
            f"{'sim' if c['obrigatoria'] else 'não'} | {key} | "
            f"{desc_cell} | {val_cell} | {fonte_cell} |"
        )

    table_refs = refs.get(table["nome"])
    if table_refs:
        lines += ["", "Referenciada por: " + ", ".join(f"`{r}`" for r in sorted(set(table_refs)))]

    lines += ["", "---", FONTE_LEGENDA]
    return "\n".join(lines) + "\n"


def print_stats(schema_list: list[dict], merged: dict[str, dict], files: list[Path]) -> None:
    """Imprime métricas de cobertura e distribuição por fonte."""
    total_tables = len(schema_list)
    total_cols = sum(len(t["colunas"]) for t in schema_list)
    covered_tables = len(merged)
    covered_cols = sum(len(t["colunas"]) for t in merged.values())

    table_by_fonte: Counter[str] = Counter(t["fonte"] for t in merged.values() if t["fonte"])
    col_by_fonte: Counter[str] = Counter(
        c["fonte"]
        for t in merged.values()
        for c in t["colunas"].values()
        if c["fonte"]
    )

    pct_tables = (covered_tables / total_tables * 100) if total_tables else 0.0
    pct_cols = (covered_cols / total_cols * 100) if total_cols else 0.0

    print(f"Arquivos de overlay: {len(files)}")
    print(f"Tabelas cobertas: {covered_tables}/{total_tables} ({pct_tables:.1f}%)")
    print(f"Colunas cobertas: {covered_cols}/{total_cols} ({pct_cols:.1f}%)")
    print("Tabelas por fonte:")
    for fonte in FONTES_VALIDAS:
        print(f"  - {fonte}: {table_by_fonte.get(fonte, 0)}")
    print("Colunas por fonte:")
    for fonte in FONTES_VALIDAS:
        print(f"  - {fonte}: {col_by_fonte.get(fonte, 0)}")


def apply_dicionario(
    schema_path: Path = DEFAULT_SCHEMA,
    dict_dir: Path = DEFAULT_DICT_DIR,
    tables_dir: Path = DEFAULT_TABLES_DIR,
) -> int:
    """Valida os overlays e regenera apenas as páginas Markdown das tabelas cobertas."""
    schema_list = load_schema(schema_path)
    merged, errors, files = load_and_validate_overlays(schema_list, dict_dir)

    if errors:
        print(f"Erros de validação ({len(errors)}):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    if not files:
        print(f"Nenhum arquivo JSON encontrado em {dict_dir}; nada aplicado.")
        return 0

    refs: dict[str, list[str]] = defaultdict(list)
    for t in schema_list:
        for fk in t["fk"]:
            refs[fk["ref_tabela"]].append(t["nome"])

    schema_map = {t["nome"]: t for t in schema_list}
    written = 0
    for tname in sorted(merged):
        table = schema_map[tname]
        out_dir = tables_dir / table["grupo"]
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f"{tname}.md"
        content = render_enriched_markdown(table, merged[tname], refs)
        out_file.write_text(content, encoding="utf-8", newline="\n")
        written += 1

    print(f"Dicionário aplicado: {written} página(s) atualizada(s) a partir de {len(files)} arquivo(s).")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Valida e aplica overlays de dicionário ao esquema Markdown.")
    ap.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA, help="Caminho para schema.json")
    ap.add_argument("--dicionario", type=Path, default=DEFAULT_DICT_DIR, help="Diretório com overlays *.json")
    ap.add_argument("--tables-dir", type=Path, default=DEFAULT_TABLES_DIR, help="Diretório schema/tables")
    ap.add_argument("--check", action="store_true", help="Apenas valida os overlays sem gravar arquivos.")
    ap.add_argument("--stats", action="store_true", help="Exibe estatísticas de cobertura sem gravar arquivos.")
    args = ap.parse_args(argv)

    try:
        schema_list = load_schema(args.schema)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"Erro ao ler schema: {exc}", file=sys.stderr)
        return 1

    if args.check or args.stats:
        merged, errors, files = load_and_validate_overlays(schema_list, args.dicionario)
        if args.stats:
            print_stats(schema_list, merged, files)
        if errors:
            print(f"Erros de validação ({len(errors)}):", file=sys.stderr)
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
            return 1
        if args.check:
            print(f"OK: {len(files)} arquivo(s), {len(merged)} tabela(s) validada(s) sem erros.")
        return 0

    return apply_dicionario(
        schema_path=args.schema,
        dict_dir=args.dicionario,
        tables_dir=args.tables_dir,
    )


if __name__ == "__main__":
    sys.exit(main())
