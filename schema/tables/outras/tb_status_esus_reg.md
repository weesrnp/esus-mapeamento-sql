# tb_status_esus_reg

Tipo: tabela  
Grupo: outras  
Colunas: 8

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_status_esus_reg` | `bigint` | sim | PK |
| 2 | `co_esus_regulacao` | `bigint` | sim |  |
| 3 | `no_status` | `character varying(255)` | sim |  |
| 4 | `ds_sigla` | `character varying(20)` | não |  |
| 5 | `ds_cor` | `character varying(20)` | não |  |
| 6 | `st_agendado` | `integer` | sim |  |
| 7 | `st_confirmado` | `integer` | sim |  |
| 8 | `st_cancelado` | `integer` | sim |  |

Referenciada por: `tb_solic_evol_status_esus_reg`, `tb_solicitacao_esus_reg`
