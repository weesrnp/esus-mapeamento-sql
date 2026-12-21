# tb_solic_evol_status_esus_reg

Tipo: tabela  
Grupo: outras  
Colunas: 6

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_solic_evol_status_esreg` | `bigint` | sim | PK |
| 2 | `co_solicitacao_esus_reg` | `bigint` | sim | FK → tb_solicitacao_esus_reg |
| 3 | `co_status_esus_reg` | `bigint` | sim | FK → tb_status_esus_reg |
| 4 | `dt_alteracao` | `timestamp without time zone` | sim |  |
| 5 | `ds_justificativa` | `text` | não |  |
| 6 | `nu_cpf_operador` | `character varying(11)` | não |  |

Referenciada por: `tb_solicitacao_esus_reg`
