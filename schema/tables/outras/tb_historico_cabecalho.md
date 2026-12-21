# tb_historico_cabecalho

Tipo: tabela  
Grupo: outras  
Colunas: 18

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_historico_cabecalho` | `bigint` | sim | PK |
| 2 | `co_unico_registro` | `character varying(255)` | não |  |
| 3 | `nu_cpf_cns_cidadao` | `character varying(15)` | não |  |
| 4 | `nu_cns_prof` | `character varying(15)` | não |  |
| 5 | `co_cbo` | `character varying(255)` | não |  |
| 6 | `nu_cnes_unid` | `character varying(50)` | não |  |
| 7 | `co_turno` | `bigint` | não |  |
| 8 | `nu_ine` | `character varying(255)` | não |  |
| 9 | `dt_atendimento` | `timestamp with time zone` | não |  |
| 10 | `co_tipo_atendimento` | `bigint` | não |  |
| 11 | `co_tipo_apresentacao` | `bigint` | não |  |
| 12 | `co_subtipo_atendimento` | `bigint` | não |  |
| 13 | `co_tipo_consulta` | `bigint` | não |  |
| 14 | `co_origem_atendimento` | `bigint` | não |  |
| 15 | `co_prontuario` | `bigint` | não | FK → tb_prontuario |
| 16 | `nu_cpf_estagiario` | `character varying(11)` | não |  |
| 17 | `co_cbo_estagiario` | `character varying(10)` | não |  |
| 18 | `st_retificado` | `integer` | não |  |

Referenciada por: `rl_historico_cabecalho`
