"""Compara dois arquivos schema.json e resume mudancas estruturais entre versoes do PEC.

Uso sem banco nem dependencias externas:
    python scripts/diff_schema.py antes.json depois.json
    python scripts/diff_schema.py antes.json depois.json --de-label "5.6.1" --para-label "6.0.2" --out diff.md
    python scripts/diff_schema.py antes.json depois.json --format json
    python scripts/diff_schema.py antes.json depois.json --exit-code
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


def _fk_key(fk: dict[str, Any]) -> tuple[tuple[str, ...], str, tuple[str, ...]]:
    return (
        tuple(fk.get("colunas") or ()),
        str(fk.get("ref_tabela") or ""),
        tuple(fk.get("ref_colunas") or ()),
    )


def _stats(schema: dict[str, dict[str, Any]]) -> dict[str, int]:
    tabelas = sum(1 for t in schema.values() if t.get("tipo") == "tabela")
    visoes = len(schema) - tabelas
    colunas = sum(len(t.get("colunas") or ()) for t in schema.values())
    fks = sum(len(t.get("fk") or ()) for t in schema.values())
    return {
        "objetos": len(schema),
        "tabelas": tabelas,
        "visoes": visoes,
        "colunas": colunas,
        "fks": fks,
    }


def load_schema(path: Path) -> dict[str, dict[str, Any]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError(f"{path}: esperado JSON com lista de tabelas/views")
    return {t["nome"]: t for t in raw}


def compute_diff(
    old: dict[str, dict[str, Any]],
    new: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    added_tables = [
        {
            "nome": name,
            "tipo": new[name].get("tipo", "tabela"),
            "grupo": new[name].get("grupo", "outras"),
            "colunas": len(new[name].get("colunas") or ()),
        }
        for name in sorted(set(new) - set(old))
    ]
    removed_tables = [
        {
            "nome": name,
            "tipo": old[name].get("tipo", "tabela"),
            "grupo": old[name].get("grupo", "outras"),
            "colunas": len(old[name].get("colunas") or ()),
        }
        for name in sorted(set(old) - set(new))
    ]

    columns_changed: list[dict[str, Any]] = []
    constraints_changed: list[dict[str, Any]] = []

    for name in sorted(set(old) & set(new)):
        ot, nt = old[name], new[name]
        oc = {c["nome"]: c for c in (ot.get("colunas") or ())}
        nc = {c["nome"]: c for c in (nt.get("colunas") or ())}

        add_cols = sorted(set(nc) - set(oc))
        rem_cols = sorted(set(oc) - set(nc))
        type_changes = []
        null_changes = []
        for col in sorted(set(oc) & set(nc)):
            if oc[col].get("tipo") != nc[col].get("tipo"):
                type_changes.append({
                    "coluna": col,
                    "antes": oc[col].get("tipo"),
                    "depois": nc[col].get("tipo"),
                })
            if bool(oc[col].get("obrigatoria")) != bool(nc[col].get("obrigatoria")):
                null_changes.append({
                    "coluna": col,
                    "antes": bool(oc[col].get("obrigatoria")),
                    "depois": bool(nc[col].get("obrigatoria")),
                })

        if add_cols or rem_cols or type_changes or null_changes:
            columns_changed.append({
                "nome": name,
                "adicionadas": add_cols,
                "removidas": rem_cols,
                "tipo_alterado": type_changes,
                "obrigatoriedade_alterada": null_changes,
            })

        old_pk = list(ot.get("pk") or ())
        new_pk = list(nt.get("pk") or ())
        old_fks = {_fk_key(fk) for fk in (ot.get("fk") or ())}
        new_fks = {_fk_key(fk) for fk in (nt.get("fk") or ())}
        add_fks = [
            {"colunas": list(k[0]), "ref_tabela": k[1], "ref_colunas": list(k[2])}
            for k in sorted(new_fks - old_fks)
        ]
        rem_fks = [
            {"colunas": list(k[0]), "ref_tabela": k[1], "ref_colunas": list(k[2])}
            for k in sorted(old_fks - new_fks)
        ]
        if old_pk != new_pk or add_fks or rem_fks:
            constraints_changed.append({
                "nome": name,
                "pk_antes": old_pk if old_pk != new_pk else None,
                "pk_depois": new_pk if old_pk != new_pk else None,
                "fk_adicionadas": add_fks,
                "fk_removidas": rem_fks,
            })

    has_breaking = bool(
        removed_tables
        or any(c["removidas"] or c["tipo_alterado"] for c in columns_changed)
    )

    return {
        "resumo": {
            "antes": _stats(old),
            "depois": _stats(new),
            "tabelas_adicionadas": len(added_tables),
            "tabelas_removidas": len(removed_tables),
            "tabelas_com_colunas_alteradas": len(columns_changed),
            "tabelas_com_chaves_alteradas": len(constraints_changed),
            "quebras_potenciais": has_breaking,
        },
        "tabelas_adicionadas": added_tables,
        "tabelas_removidas": removed_tables,
        "colunas_alteradas": columns_changed,
        "chaves_alteradas": constraints_changed,
    }


def _fmt_delta(a: int, b: int) -> str:
    d = b - a
    return f"+{d}" if d > 0 else str(d)


def _fmt_fk(fk: dict[str, Any]) -> str:
    cols = ", ".join(fk["colunas"])
    ref_cols = ", ".join(fk["ref_colunas"])
    return f"({cols}) → `{fk['ref_tabela']}`({ref_cols})"


def render_markdown(diff: dict[str, Any], de_label: str, para_label: str) -> str:
    r = diff["resumo"]
    a, b = r["antes"], r["depois"]
    lines = [
        f"# Diff do esquema: {de_label} → {para_label}",
        "",
        f"| Métrica | {de_label} | {para_label} | Delta |",
        "|---|--:|--:|--:|",
    ]
    for key, label in [
        ("tabelas", "Tabelas"),
        ("visoes", "Views / MVs"),
        ("colunas", "Colunas"),
        ("fks", "Chaves estrangeiras"),
    ]:
        lines.append(f"| {label} | {a[key]} | {b[key]} | {_fmt_delta(a[key], b[key])} |")

    lines += ["", "## Quebras potenciais (tabelas/colunas removidas ou tipo alterado)", ""]
    breaking_lines: list[str] = []
    for t in diff["tabelas_removidas"]:
        breaking_lines.append(f"- Tabela removida: `{t['nome']}` ({t['grupo']}, {t['colunas']} colunas)")
    for c in diff["colunas_alteradas"]:
        for col in c["removidas"]:
            breaking_lines.append(f"- Coluna removida: `{c['nome']}.{col}`")
        for tc in c["tipo_alterado"]:
            breaking_lines.append(
                f"- Tipo alterado: `{c['nome']}.{tc['coluna']}` (`{tc['antes']}` → `{tc['depois']}`)"
            )
    lines += breaking_lines if breaking_lines else ["- Nenhuma quebra potencial detectada."]

    lines += ["", f"## Tabelas e views adicionadas ({len(diff['tabelas_adicionadas'])})", ""]
    if diff["tabelas_adicionadas"]:
        by_group: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for t in diff["tabelas_adicionadas"]:
            by_group[t["grupo"]].append(t)
        for g in sorted(by_group):
            lines.append(f"### {g} ({len(by_group[g])})")
            for t in by_group[g]:
                lines.append(f"- `{t['nome']}` ({t['tipo']}, {t['colunas']} colunas)")
            lines.append("")
    else:
        lines += ["- Nenhuma.", ""]

    lines += [f"## Tabelas com mudança de colunas ({len(diff['colunas_alteradas'])})", ""]
    if diff["colunas_alteradas"]:
        lines += [
            "| Tabela | Adicionadas | Removidas | Tipo / NOT NULL |",
            "|---|---|---|---|",
        ]
        for c in diff["colunas_alteradas"]:
            add_s = ", ".join(f"`{x}`" for x in c["adicionadas"]) or "—"
            rem_s = ", ".join(f"`{x}`" for x in c["removidas"]) or "—"
            mods = [f"`{x['coluna']}`: `{x['antes']}` → `{x['depois']}`" for x in c["tipo_alterado"]]
            mods += [
                f"`{x['coluna']}` NOT NULL: {'sim' if x['antes'] else 'não'} → {'sim' if x['depois'] else 'não'}"
                for x in c["obrigatoriedade_alterada"]
            ]
            lines.append(f"| `{c['nome']}` | {add_s} | {rem_s} | {'; '.join(mods) or '—'} |")
    else:
        lines.append("- Nenhuma.")

    lines += ["", f"## Alterações de chaves primárias e estrangeiras ({len(diff['chaves_alteradas'])})", ""]
    if diff["chaves_alteradas"]:
        for ch in diff["chaves_alteradas"]:
            parts: list[str] = []
            if ch["pk_antes"] is not None or ch["pk_depois"] is not None:
                parts.append(f"PK `{ch['pk_antes']}` → `{ch['pk_depois']}`")
            if ch["fk_adicionadas"]:
                parts.append("+FK: " + ", ".join(_fmt_fk(fk) for fk in ch["fk_adicionadas"]))
            if ch["fk_removidas"]:
                parts.append("-FK: " + ", ".join(_fmt_fk(fk) for fk in ch["fk_removidas"]))
            lines.append(f"- `{ch['nome']}`: " + " | ".join(parts))
    else:
        lines.append("- Nenhuma.")

    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Compara dois arquivos schema.json do e-SUS PEC.")
    ap.add_argument("antes", type=Path, help="Caminho do schema.json anterior")
    ap.add_argument("depois", type=Path, help="Caminho do schema.json novo")
    ap.add_argument("--de-label", default=None, help="Rótulo da versão anterior")
    ap.add_argument("--para-label", default=None, help="Rótulo da versão nova")
    ap.add_argument("--format", choices=("md", "json"), default="md", help="Formato de saída")
    ap.add_argument("--out", type=Path, default=None, help="Arquivo de saída (padrão: stdout)")
    ap.add_argument(
        "--exit-code",
        action="store_true",
        help="Retorna código 1 se houver quebra potencial (tabela/coluna removida ou tipo alterado)",
    )
    args = ap.parse_args(argv)

    try:
        old = load_schema(args.antes)
        new = load_schema(args.depois)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2

    diff = compute_diff(old, new)
    de_label = args.de_label or args.antes.stem
    para_label = args.para_label or args.depois.stem

    if args.format == "json":
        output = json.dumps(diff, ensure_ascii=False, indent=2) + "\n"
    else:
        output = render_markdown(diff, de_label, para_label)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
    else:
        print(output, end="")

    if args.exit_code and diff["resumo"]["quebras_potenciais"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
