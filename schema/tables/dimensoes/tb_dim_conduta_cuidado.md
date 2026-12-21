# tb_dim_conduta_cuidado

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de condutas do Cuidado Compartilhado, criada para contextualizar tb_fat_cuidado_compartilhado.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_conduta_cuidado` | `bigint` | sim | PK | Chave primária sequencial da dimensão de conduta do cuidado compartilhado. |  | `inferida` |
| 2 | `nu_identificador` | `character varying(10)` | sim |  | Código identificador da conduta do cuidado compartilhado. |  | `inferida` |
| 3 | `ds_conduta_cuidado` | `character varying(100)` | sim |  | Descrição da conduta ou evolução registrada no cuidado compartilhado. |  | `inferida` |

Referenciada por: `tb_fat_cuidado_compartilhado`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
