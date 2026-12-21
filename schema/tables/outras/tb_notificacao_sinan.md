# tb_notificacao_sinan

Tipo: tabela  
Grupo: outras  
Colunas: 5

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_notificacao_sinan` | `bigint` | sim | PK |
| 2 | `co_atend_prof` | `bigint` | sim | FK → tb_atend_prof |
| 3 | `co_unico_notificacao_sinan` | `character varying(36)` | sim |  |
| 4 | `nu_versao_api` | `character varying(10)` | sim |  |
| 5 | `ds_conteudo` | `text` | sim |  |

Referenciada por: `rl_notificacao_sinan_agravo`, `tb_notificacao_sinan_envio`
