# tb_dim_prioridade_cuidado

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de classificação de prioridade do cuidado compartilhado e encaminhamentos (4 FKs em fatos).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_prioridade_cuidado` | `bigint` | sim | PK | Chave primária sequencial da dimensão de prioridade do cuidado. |  | `inferida` |
| 2 | `nu_identificador` | `character varying(10)` | sim |  | Código identificador do nível de prioridade. |  | `inferida` |
| 3 | `ds_prioridade_cuidado` | `character varying(100)` | sim |  | Descrição da classificação de prioridade do cuidado compartilhado ou encaminhamento. |  | `inferida` |

Referenciada por: `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atend_odonto_encaminham`, `tb_fat_cuidado_compartilhado`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
