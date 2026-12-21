# ta_solic_evol_status_esus_reg

Tipo: tabela  
Grupo: auditoria  
Colunas: 9

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tasolicevolstatusesusrg` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_solic_evol_status_esreg` | `bigint` | não |  |
| 5 | `co_solicitacao_esus_reg` | `bigint` | não |  |
| 6 | `co_status_esus_reg` | `bigint` | não |  |
| 7 | `dt_alteracao` | `timestamp without time zone` | não |  |
| 8 | `ds_justificativa` | `text` | não |  |
| 9 | `nu_cpf_operador` | `character varying(11)` | não |  |
