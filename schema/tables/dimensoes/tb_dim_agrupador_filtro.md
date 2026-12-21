# tb_dim_agrupador_filtro

Tipo: tabela  
Grupo: dimensoes  
Colunas: 7  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de agrupadores de filtro usada para organizar filtros e agrupamentos dos relatórios do PEC.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_agrupador_filtro` | `bigint` | sim | PK | Chave primária sequencial da dimensão de agrupador de filtro. |  | `inferida` |
| 2 | `co_dim_municipio` | `bigint` | não |  | Referência lógica ao código da dimensão de município (tb_dim_municipio), sem FK declarada no esquema. |  | `inferida` |
| 3 | `co_dim_unidade_saude` | `bigint` | não |  | Referência lógica ao código da dimensão de unidade de saúde (tb_dim_unidade_saude), sem FK declarada no esquema. |  | `inferida` |
| 4 | `co_dim_equipe` | `bigint` | não |  | Referência lógica ao código da dimensão de equipe (tb_dim_equipe), sem FK declarada no esquema. |  | `inferida` |
| 5 | `co_dim_profissional` | `bigint` | não |  | Referência lógica ao código da dimensão de profissional (tb_dim_profissional), sem FK declarada no esquema. |  | `inferida` |
| 6 | `co_dim_cbo` | `bigint` | não |  | Referência lógica ao código da dimensão de CBO (tb_dim_cbo), sem FK declarada no esquema. |  | `inferida` |
| 7 | `nu_micro_area` | `character varying(3)` | não |  | Número ou código da microárea associada ao agrupador de filtro (ex.: 'FA' para fora de área quando aplicável). |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
