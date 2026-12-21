# tb_pais_sinan

Tipo: tabela  
Grupo: outras  
Colunas: 4

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_pais_sinan` | `bigint` | sim | PK |
| 2 | `co_pais` | `bigint` | sim | FK → tb_pais |
| 3 | `nu_pais_sinan` | `integer` | sim |  |
| 4 | `no_pais_sinan` | `character varying(60)` | sim |  |
