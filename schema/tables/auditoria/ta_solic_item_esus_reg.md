# ta_solic_item_esus_reg

Tipo: tabela  
Grupo: auditoria  
Colunas: 6

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tasolicitemesusreg` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_solic_item_esus_reg` | `bigint` | não |  |
| 5 | `co_solicitacao_esus_reg` | `bigint` | não |  |
| 6 | `co_procedimento_esus_reg` | `bigint` | não |  |
