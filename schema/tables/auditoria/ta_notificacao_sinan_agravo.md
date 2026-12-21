# ta_notificacao_sinan_agravo

Tipo: tabela  
Grupo: auditoria  
Colunas: 7

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tanotificacaosinanagrav` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_notif_sinan_agravo` | `bigint` | não |  |
| 5 | `co_notificacao_sinan` | `bigint` | não |  |
| 6 | `co_cid10` | `bigint` | não |  |
| 7 | `tp_situacao` | `character varying(50)` | não |  |
