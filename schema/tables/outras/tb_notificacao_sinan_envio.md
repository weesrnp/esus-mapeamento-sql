# tb_notificacao_sinan_envio

Tipo: tabela  
Grupo: outras  
Colunas: 7

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_notif_sinan_envio` | `bigint` | sim | PK |
| 2 | `co_notificacao_sinan` | `bigint` | sim | FK → tb_notificacao_sinan |
| 3 | `co_protocolo_sinan` | `character varying(36)` | não |  |
| 4 | `tp_situacao_envio` | `character varying(50)` | sim |  |
| 5 | `nu_notificacao_sinan` | `character varying(20)` | não |  |
| 6 | `dt_ultimo_envio` | `timestamp without time zone` | não |  |
| 7 | `ds_erros` | `text` | não |  |
