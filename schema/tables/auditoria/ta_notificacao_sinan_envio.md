# ta_notificacao_sinan_envio

Tipo: tabela  
Grupo: auditoria  
Colunas: 10

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tanotificacaosinanenvio` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_notif_sinan_envio` | `bigint` | não |  |
| 5 | `co_notificacao_sinan` | `bigint` | não |  |
| 6 | `co_protocolo_sinan` | `character varying(36)` | não |  |
| 7 | `tp_situacao_envio` | `character varying(50)` | não |  |
| 8 | `nu_notificacao_sinan` | `character varying(20)` | não |  |
| 9 | `dt_ultimo_envio` | `timestamp without time zone` | não |  |
| 10 | `ds_erros` | `text` | não |  |
