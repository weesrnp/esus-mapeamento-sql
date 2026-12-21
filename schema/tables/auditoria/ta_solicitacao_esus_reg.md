# ta_solicitacao_esus_reg

Tipo: tabela  
Grupo: auditoria  
Colunas: 42

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_tasolicitacaoesusreg` | `bigint` | sim | PK |
| 2 | `co_tipo_auditoria` | `character(1)` | não |  |
| 3 | `dt_auditoria` | `timestamp without time zone` | não |  |
| 4 | `co_seq_solicitacao_esus_reg` | `bigint` | não |  |
| 5 | `co_esus_regulacao` | `bigint` | não |  |
| 6 | `co_atend_prof` | `bigint` | não |  |
| 7 | `co_prontuario` | `bigint` | não |  |
| 8 | `co_lotacao` | `bigint` | não |  |
| 9 | `no_tipo_solicitacao` | `character varying(255)` | não |  |
| 10 | `co_procedimento_esus_reg` | `bigint` | não |  |
| 11 | `co_central_solicitante` | `bigint` | não |  |
| 12 | `co_central_executante` | `bigint` | não |  |
| 13 | `co_estabelecimento_solicitante` | `character varying(7)` | não |  |
| 14 | `nu_cpf_operador_solicitante` | `character varying(11)` | não |  |
| 15 | `nu_cpf_cns_prof_solicitante` | `character varying(15)` | não |  |
| 16 | `co_cid10` | `bigint` | não |  |
| 17 | `ds_justificativa` | `text` | não |  |
| 18 | `dt_pedido_medico` | `date` | não |  |
| 19 | `st_retorno` | `integer` | não |  |
| 20 | `st_alergico` | `integer` | não |  |
| 21 | `ds_alergia` | `text` | não |  |
| 22 | `st_deficiente` | `integer` | não |  |
| 23 | `ds_deficiencia` | `text` | não |  |
| 24 | `st_judicial` | `integer` | não |  |
| 25 | `ds_dados_judiciais` | `text` | não |  |
| 26 | `co_status_esus_regulacao` | `bigint` | não |  |
| 27 | `co_classif_risco_esus_reg` | `bigint` | não |  |
| 28 | `co_ultima_evol_status` | `bigint` | não |  |
| 29 | `dt_solicitacao` | `timestamp without time zone` | não |  |
| 30 | `dt_ultima_sincronizacao` | `timestamp without time zone` | não |  |
| 31 | `no_status_envio` | `character varying(20)` | não |  |
| 32 | `qt_tentativas_envio` | `integer` | não |  |
| 33 | `dt_ultimo_envio` | `timestamp without time zone` | não |  |
| 34 | `ds_erro_envio` | `character varying(2000)` | não |  |
| 35 | `co_unidade_saude_solicitante` | `bigint` | não |  |
| 36 | `co_prof_solicitante` | `bigint` | não |  |
| 37 | `no_estabelecimento_executante` | `character varying(255)` | não |  |
| 38 | `no_prof_executante` | `character varying(255)` | não |  |
| 39 | `dt_autorizacao` | `timestamp without time zone` | não |  |
| 40 | `dt_agendamento` | `timestamp without time zone` | não |  |
| 41 | `co_chave_confirmacao` | `character varying(255)` | não |  |
| 42 | `co_status_esus_reg` | `bigint` | não |  |
