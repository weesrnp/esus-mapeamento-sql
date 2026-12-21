# tb_numeracao_receita_sncr

Tipo: tabela  
Grupo: outras  
Colunas: 9

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_numeracao_receita_sncr` | `bigint` | sim | PK |
| 2 | `nu_numeracao` | `character varying(32)` | sim |  |
| 3 | `tp_receita` | `integer` | sim | FK → tb_tipo_receita |
| 4 | `co_prof` | `bigint` | sim | FK → tb_prof |
| 5 | `dt_obtencao` | `timestamp without time zone` | sim |  |
| 6 | `no_status` | `character varying(16)` | sim |  |
| 7 | `co_tentativa_geracao` | `character varying(36)` | não |  |
| 8 | `dt_reserva` | `timestamp without time zone` | não |  |
| 9 | `ds_codigo_prescricao_digital` | `character varying(64)` | não |  |

Referenciada por: `tb_receita_medicamento`
