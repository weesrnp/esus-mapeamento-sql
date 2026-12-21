# tb_dim_grupo_atendimento

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de grupo de atendimento prioritário/alvo para vacinação, referenciada em tb_fat_vacinacao_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_grupo_atendimento` | `bigint` | sim | PK | Chave primária sequencial da dimensão de grupo de atendimento. |  | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | não |  | Número identificador do grupo de atendimento. |  | `campo` |
| 3 | `ds_grupo_atendimento` | `character varying(100)` | não |  | Descrição do grupo de atendimento. |  | `campo` |

Referenciada por: `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
