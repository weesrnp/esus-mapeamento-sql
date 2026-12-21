# tb_receita_medicamento

Tipo: tabela  
Grupo: outras  
Colunas: 34

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_receita_medicamento` | `bigint` | sim | PK |
| 2 | `no_posologia` | `character varying(200)` | não |  |
| 3 | `qt_receitada` | `integer` | não |  |
| 4 | `co_aplicacao_medicamento` | `bigint` | não | FK → tb_aplicacao_medicamento |
| 5 | `st_uso_continuo` | `integer` | sim |  |
| 6 | `co_medicamento` | `bigint` | sim | FK → tb_medicamento |
| 7 | `dt_inicio_tratamento` | `date` | não |  |
| 8 | `dt_fim_tratamento` | `date` | não |  |
| 9 | `qt_duracao_tratamento` | `integer` | não |  |
| 10 | `ds_dose` | `character varying(100)` | não |  |
| 11 | `tp_frequencia_dose` | `bigint` | não | FK → tb_receita_tipo_frequencia |
| 12 | `ds_frequencia_dose` | `character varying(25)` | não |  |
| 13 | `st_registro_manual` | `integer` | não |  |
| 14 | `st_dose_unica` | `integer` | não |  |
| 15 | `ds_recomendacao` | `text` | não |  |
| 16 | `qt_periodo_frequencia` | `integer` | não |  |
| 17 | `tp_un_medida_tempo_frequencia` | `bigint` | não |  |
| 18 | `tp_un_medida_tempo_tratamento` | `bigint` | não | FK → tb_unidade_medida_tempo |
| 19 | `co_atend_prof` | `bigint` | não | FK → tb_atend_prof |
| 20 | `tp_receita` | `integer` | não | FK → tb_tipo_receita |
| 21 | `st_interrompido` | `integer` | sim |  |
| 22 | `ds_observacao_interrupcao` | `text` | não |  |
| 23 | `dt_interrupcao` | `date` | não |  |
| 24 | `co_unico_presc_med_rnds` | `character varying(96)` | não |  |
| 25 | `ds_codigo_prescricao_digital` | `character varying(64)` | não |  |
| 26 | `qt_dose` | `character varying(25)` | não |  |
| 27 | `co_unidade_medida_dose` | `bigint` | não | FK → tb_unidade_medida |
| 28 | `qt_dose_manha` | `character varying(25)` | não |  |
| 29 | `qt_dose_tarde` | `character varying(25)` | não |  |
| 30 | `qt_dose_noite` | `character varying(25)` | não |  |
| 31 | `co_receita_uso_continuo_grupo` | `bigint` | não | FK → tb_receita_medicamento |
| 32 | `co_cid10` | `bigint` | não | FK → tb_cid10 |
| 33 | `co_ciap` | `bigint` | não | FK → tb_ciap |
| 34 | `co_numeracao_receita_sncr` | `bigint` | não | FK → tb_numeracao_receita_sncr |

Referenciada por: `tb_medicamento_uso_continuo`, `tb_receita_medicamento`
