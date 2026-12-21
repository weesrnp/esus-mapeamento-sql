# tb_solicitacao_esus_reg

Tipo: tabela  
Grupo: outras  
Colunas: 38

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_solicitacao_esus_reg` | `bigint` | sim | PK |
| 2 | `co_esus_regulacao` | `bigint` | não |  |
| 3 | `co_atend_prof` | `bigint` | sim | FK → tb_atend_prof |
| 4 | `co_prontuario` | `bigint` | sim | FK → tb_prontuario |
| 5 | `co_lotacao` | `bigint` | sim | FK → tb_lotacao |
| 6 | `no_tipo_solicitacao` | `character varying(255)` | sim |  |
| 7 | `co_procedimento_esus_reg` | `bigint` | sim | FK → tb_procedimento_esus_reg |
| 8 | `co_central_solicitante` | `bigint` | sim |  |
| 9 | `co_central_executante` | `bigint` | sim |  |
| 10 | `co_estabelecimento_solicitante` | `character varying(7)` | sim |  |
| 11 | `nu_cpf_operador_solicitante` | `character varying(11)` | sim |  |
| 12 | `nu_cpf_cns_prof_solicitante` | `character varying(15)` | sim |  |
| 13 | `co_cid10` | `bigint` | sim | FK → tb_cid10 |
| 14 | `ds_justificativa` | `text` | sim |  |
| 15 | `dt_pedido_medico` | `date` | sim |  |
| 16 | `st_retorno` | `integer` | não |  |
| 17 | `st_alergico` | `integer` | sim |  |
| 18 | `ds_alergia` | `text` | não |  |
| 19 | `st_deficiente` | `integer` | sim |  |
| 20 | `ds_deficiencia` | `text` | não |  |
| 21 | `st_judicial` | `integer` | sim |  |
| 22 | `ds_dados_judiciais` | `text` | não |  |
| 24 | `co_classif_risco_esus_reg` | `bigint` | sim | FK → tb_classif_risco_esus_reg |
| 25 | `co_ultima_evol_status` | `bigint` | não | FK → tb_solic_evol_status_esus_reg |
| 26 | `dt_solicitacao` | `timestamp without time zone` | não |  |
| 27 | `dt_ultima_sincronizacao` | `timestamp without time zone` | não |  |
| 28 | `no_status_envio` | `character varying(20)` | sim |  |
| 29 | `qt_tentativas_envio` | `integer` | sim |  |
| 30 | `dt_ultimo_envio` | `timestamp without time zone` | não |  |
| 31 | `ds_erro_envio` | `character varying(2000)` | não |  |
| 32 | `co_unidade_saude_solicitante` | `bigint` | sim | FK → tb_unidade_saude |
| 33 | `co_prof_solicitante` | `bigint` | sim | FK → tb_prof |
| 34 | `no_estabelecimento_executante` | `character varying(255)` | não |  |
| 35 | `no_prof_executante` | `character varying(255)` | não |  |
| 36 | `dt_autorizacao` | `timestamp without time zone` | não |  |
| 37 | `dt_agendamento` | `timestamp without time zone` | não |  |
| 38 | `co_chave_confirmacao` | `character varying(255)` | não |  |
| 39 | `co_status_esus_reg` | `bigint` | não | FK → tb_status_esus_reg |

Referenciada por: `tb_solic_evol_risco_esus_reg`, `tb_solic_evol_status_esus_reg`, `tb_solic_item_esus_reg`
