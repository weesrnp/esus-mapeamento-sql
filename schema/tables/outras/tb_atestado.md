# tb_atestado

Tipo: tabela  
Grupo: outras  
Colunas: 9

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_atestado` | `bigint` | sim | PK |
| 2 | `ds_atestado` | `text` | não |  |
| 3 | `co_atend_prof` | `bigint` | não | FK → tb_atend_prof |
| 4 | `co_prontuario` | `bigint` | não | FK → tb_prontuario |
| 5 | `tp_atestado` | `integer` | não |  |
| 6 | `dt_afastamento` | `timestamp without time zone` | não |  |
| 7 | `nu_dias` | `integer` | não |  |
| 8 | `co_cid10` | `bigint` | não | FK → tb_cid10 |
| 9 | `st_assinado_digitalmente` | `integer` | não |  |
