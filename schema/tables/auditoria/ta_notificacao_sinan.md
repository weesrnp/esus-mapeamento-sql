# ta_notificacao_sinan

Tipo: tabela  
Grupo: auditoria  
Colunas: 8

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tanotificacaosinan` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_notificacao_sinan` | `bigint` | não |  |
| 5 | `co_atend_prof` | `bigint` | não |  |
| 6 | `co_unico_notificacao_sinan` | `character varying(36)` | não |  |
| 7 | `nu_versao_api` | `character varying(10)` | não |  |
| 8 | `ds_conteudo` | `text` | não |  |
