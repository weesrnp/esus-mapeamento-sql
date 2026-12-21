# tb_classif_risco_esus_reg

Tipo: tabela  
Grupo: outras  
Colunas: 5

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_classif_risco_esus_reg` | `bigint` | sim | PK |
| 2 | `co_esus_regulacao` | `bigint` | sim |  |
| 3 | `no_classif_risco` | `character varying(255)` | sim |  |
| 4 | `ds_classif_risco` | `character varying(255)` | não |  |
| 5 | `ds_cor` | `character varying(20)` | sim |  |

Referenciada por: `tb_solic_evol_risco_esus_reg`, `tb_solicitacao_esus_reg`
