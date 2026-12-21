# tb_problema_evolucao

Tipo: tabela  
Grupo: outras  
Colunas: 12

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_problema_evolucao` | `bigint` | sim | PK |
| 2 | `ds_observacao` | `character varying(255)` | não |  |
| 3 | `co_situacao_problema` | `bigint` | sim | FK → tb_situacao_problema |
| 4 | `co_atend_prof` | `bigint` | não | FK → tb_atend_prof |
| 5 | `co_unico_problema` | `bigint` | não |  |
| 6 | `dt_inicio_problema` | `date` | não |  |
| 7 | `dt_fim_problema` | `date` | não |  |
| 8 | `st_possui_cid` | `smallint` | não |  |
| 9 | `st_possui_ciap` | `smallint` | não |  |
| 10 | `co_sequencial_evolucao` | `bigint` | sim |  |
| 11 | `co_unico_evolucao` | `character varying(44)` | sim |  |
| 12 | `st_possui_cid11` | `integer` | não |  |

Referenciada por: `tb_problema`
