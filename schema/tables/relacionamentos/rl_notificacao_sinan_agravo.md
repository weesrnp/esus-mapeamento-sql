# rl_notificacao_sinan_agravo

Tipo: tabela  
Grupo: relacionamentos  
Colunas: 4

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_notif_sinan_agravo` | `bigint` | sim | PK |
| 2 | `co_notificacao_sinan` | `bigint` | sim | FK → tb_notificacao_sinan |
| 3 | `co_cid10` | `bigint` | sim | FK → tb_cid10 |
| 4 | `tp_situacao` | `character varying(50)` | sim |  |
