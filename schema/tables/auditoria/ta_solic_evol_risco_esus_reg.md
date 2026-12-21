# ta_solic_evol_risco_esus_reg

Tipo: tabela  
Grupo: auditoria  
Colunas: 10

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tasolicevolriscoesusreg` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_solic_evol_risco_esreg` | `bigint` | não |  |
| 5 | `co_solicitacao_esus_reg` | `bigint` | não |  |
| 6 | `co_risco_anterior` | `bigint` | não |  |
| 7 | `co_risco_novo` | `bigint` | não |  |
| 8 | `dt_alteracao` | `timestamp without time zone` | não |  |
| 9 | `ds_justificativa` | `text` | não |  |
| 10 | `nu_cpf_operador` | `character varying(11)` | não |  |
