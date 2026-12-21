# tb_dim_condicao_maternal

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de condição maternal (ex.: gestante, puérpera, não gestante) referenciada na fato de vacinação.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_condicao_maternal` | `bigint` | sim | PK | Chave primária sequencial da dimensão de condição maternal. |  | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | sim |  | Identificador único da condição maternal. |  | `campo` |
| 3 | `ds_condicao` | `character varying(60)` | sim |  | Descrição da condição maternal. |  | `campo` |
| 4 | `co_ordem` | `bigint` | sim |  | Ordem de exibição da condição maternal. |  | `campo` |

Referenciada por: `tb_fat_vacinacao`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
