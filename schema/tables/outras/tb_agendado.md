# tb_agendado

Tipo: tabela  
Grupo: outras  
Colunas: 23

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_agendado` | `bigint` | sim | PK |
| 2 | `dt_agendado` | `timestamp without time zone` | sim |  |
| 3 | `hr_inicial_agendado` | `timestamp without time zone` | sim |  |
| 4 | `ds_observacao` | `character varying(400)` | não |  |
| 5 | `st_agendado` | `bigint` | sim | FK → tb_situacao_agendado |
| 6 | `co_lotacao_agendada` | `bigint` | não | FK → tb_lotacao |
| 7 | `co_motivo_reserva` | `bigint` | não | FK → tb_motivo_reserva |
| 8 | `ds_outro_motivo_reserva` | `character varying(600)` | não |  |
| 9 | `co_origem` | `bigint` | sim | FK → tb_origem |
| 10 | `co_prontuario` | `bigint` | não | FK → tb_prontuario |
| 11 | `co_ator_papel_criador` | `bigint` | não | FK → tb_ator_papel |
| 12 | `dt_criacao` | `timestamp with time zone` | não |  |
| 13 | `uuid_agendamento` | `character varying(36)` | não |  |
| 14 | `dt_ultima_tentativa_envio` | `timestamp with time zone` | não |  |
| 15 | `st_sincronizacao` | `character varying(48)` | sim |  |
| 16 | `ds_ultima_tentativa` | `text` | não |  |
| 17 | `st_cidadao_agendamento_online` | `character varying(48)` | não |  |
| 18 | `st_fora_ubs` | `integer` | sim |  |
| 19 | `co_local_atend` | `bigint` | não | FK → tb_local_atend |
| 20 | `tp_agendamento` | `integer` | não |  |
| 21 | `st_suprime_notificacao_agonl` | `integer` | não |  |
| 22 | `st_enviou_email_cidadao` | `integer` | não |  |
| 23 | `hr_final_agendado` | `timestamp without time zone` | sim |  |

Referenciada por: `tb_agend_compartilhado`, `tb_atend`, `tb_atend_prof_tipo_encam_intrn`, `tb_criador_reserva_unif_base`, `tb_cuidado_compartilhado_evol`, `tb_justificativa_agenda`
