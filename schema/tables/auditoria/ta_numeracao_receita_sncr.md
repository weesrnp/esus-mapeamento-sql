# ta_numeracao_receita_sncr

Tipo: tabela  
Grupo: auditoria  
Colunas: 12

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tanumeracaoreceitasncr` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_numeracao_receita_sncr` | `bigint` | não |  |
| 5 | `nu_numeracao` | `character varying(32)` | não |  |
| 6 | `tp_receita` | `integer` | não |  |
| 7 | `co_prof` | `bigint` | não |  |
| 8 | `dt_obtencao` | `timestamp without time zone` | não |  |
| 9 | `no_status` | `character varying(16)` | não |  |
| 10 | `co_tentativa_geracao` | `character varying(36)` | não |  |
| 11 | `dt_reserva` | `timestamp without time zone` | não |  |
| 12 | `ds_codigo_prescricao_digital` | `character varying(64)` | não |  |
