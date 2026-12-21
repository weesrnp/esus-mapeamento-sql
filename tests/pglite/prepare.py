"""Gera schema.sql e queries.json sinteticos em tests/pglite/work/ sem tocar em banco real."""
from __future__ import annotations

import json
import pathlib
import re
import runpy
import sys
import types

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
WORK = HERE / "work"
WORK.mkdir(parents=True, exist_ok=True)

sys.modules.setdefault("psycopg", types.ModuleType("psycopg"))
helper = runpy.run_path(str(ROOT / "scripts" / "validate_sql.py"))

schema = json.loads((ROOT / "schema" / "schema.json").read_text(encoding="utf-8"))
quote = lambda s: '"' + s.replace('"', '""') + '"'
ddl = "\n".join(
    "CREATE TABLE "
    + quote(t["nome"])
    + " ("
    + ", ".join(quote(c["nome"]) + " " + c["tipo"] for c in t["colunas"])
    + ");"
    for t in schema
)

paths = sorted((ROOT / "sql").rglob("*.sql"))
data = []
for p in paths:
    raw = p.read_text(encoding="utf-8-sig")
    clean = re.sub(r"--[^\n]*", "", raw).strip()
    data.append([
        p.relative_to(ROOT).as_posix(),
        helper["substitute_parameters"](clean),
        helper["extract_revisar_reason"](raw),
    ])

(WORK / "schema.sql").write_text(ddl, encoding="utf-8")
(WORK / "queries.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
print(f"schema.sql: {len(schema)} objetos | queries.json: {len(data)} arquivos SQL")
