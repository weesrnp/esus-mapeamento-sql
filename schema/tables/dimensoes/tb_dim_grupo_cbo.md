# tb_dim_grupo_cbo

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de grupos de CBO usada para agrupar ocupações nos relatórios do PEC.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_grupo_cbo` | `bigint` | sim | PK | Chave primária sequencial da dimensão de grupo de CBO. |  | `inferida` |
| 2 | `nu_grupo_cbo` | `character varying(10)` | não |  | Código identificador do grupo de CBO. |  | `inferida` |
| 3 | `ds_grupo_cbo` | `character varying(100)` | não |  | Descrição do grupo de ocupações CBO. |  | `inferida` |
| 4 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Chave estrangeira para tb_dim_cbo (ocupação pertencente ao grupo). |  | `inferida` |
| 5 | `ds_filtro` | `character varying(100)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
