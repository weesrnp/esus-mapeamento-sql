# tb_dim_grau_vulnerabilidade

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de graus de vulnerabilidade do IVCF-20, referenciada em tb_fat_ivcf.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_grau_vulnerabilidad` | `bigint` | sim | PK | Chave primária sequencial da dimensão de grau de vulnerabilidade (IVCF-20). |  | `campo` |
| 2 | `nu_identificador` | `character varying(1)` | sim |  | Identificador único do grau de vulnerabilidade. |  | `campo` |
| 3 | `ds_grau` | `character varying(60)` | sim |  | Descrição do grau de vulnerabilidade do IVCF-20. |  | `campo` |

Referenciada por: `tb_fat_ivcf`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
