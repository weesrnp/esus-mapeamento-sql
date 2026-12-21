# tb_importacao_cnes

Tipo: tabela  
Grupo: outras  
Colunas: 17

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_importacao_cnes` | `bigint` | sim | PK |
| 2 | `dt_relatorio` | `timestamp without time zone` | sim |  |
| 3 | `co_ator_papel_bkp` | `bigint` | não |  |
| 4 | `co_prof` | `bigint` | não | FK → tb_prof |
| 5 | `nu_unidades_novas` | `bigint` | não |  |
| 6 | `nu_unidades_atualizadas` | `bigint` | não |  |
| 7 | `nu_equipes_novas` | `bigint` | não |  |
| 8 | `nu_equipes_atualizadas` | `bigint` | não |  |
| 9 | `nu_profissionais_novos` | `bigint` | não |  |
| 10 | `nu_profissionais_atualizados` | `bigint` | não |  |
| 11 | `nu_lotacoes_novas` | `bigint` | não |  |
| 12 | `nu_lotacoes_atualizadas` | `bigint` | não |  |
| 13 | `co_processo` | `bigint` | não | FK → tb_processo |
| 14 | `co_localidade` | `bigint` | não | FK → tb_localidade |
| 15 | `ds_detalhes` | `text` | não |  |
| 16 | `nu_vinc_equipes_novas` | `bigint` | não |  |
| 17 | `nu_vinc_equipes_atualizadas` | `bigint` | não |  |
