# tb_fat_atend_odonto_medicament

Tipo: tabela  
Grupo: fatos  
Colunas: 37  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atend_odonto_medicament só é preenchida quando são processados registros de preescrição de medicamentos reitos em um atendimento odontológico e o atendimento em questão é processado.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atd_odo_medicam` | `bigint` | sim | PK | Código de identificação sequencial dos medicamentos registrados. |  | `oficial` |
| 2 | `co_fat_atd_odo` | `bigint` | não |  | Chave do atendimento odontológico pai (tb_fat_atendimento_odonto.co_seq_fat_atd_odnt). Na documentação Bridge 8.7.5 aparece grafada como co_fat_atd_odnt. |  | `inferida` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de ficha. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_profissional_1` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 6 | `co_dim_profissional_2` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional auxiliar. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 7 | `co_dim_cbo_1` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 8 | `co_dim_cbo_2` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional auxiliar. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 9 | `co_dim_unidade_saude_1` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 10 | `co_dim_unidade_saude_2` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional auxiliar. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 11 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 12 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional auxiliar. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 13 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 14 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 15 | `nu_atendimento` | `integer` | não |  | Uma ficha pode conter mais de um atendimento esse campo é utilizado para ordenar os atendimentos dentro um mesmo envio. |  | `oficial` |
| 16 | `nu_cns_cidadao` | `character varying(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 17 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 18 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 19 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 20 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 21 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 22 | `co_dim_catmat` | `bigint` | não | FK → tb_dim_catmat | Código CATMAT. Campo co_seq_dim_catmat da tb_dim_catmat. |  | `oficial` |
| 23 | `co_dim_dose_frequencia_medida` | `bigint` | não | FK → tb_dim_dose_frequencia_medida | Código da periodicidade da dose. Campo co_seq_dim_dose_frequencia_medida da tb_dim_dose_frequencia_medida. |  | `oficial` |
| 24 | `co_dim_duracao_tratamento_med` | `bigint` | não | FK → tb_dim_duracao_tratamento_med | Código da duração do tratamento. Campo co_seq_dim_duracao_tratamento_med da tb_dim_duracao_tratamento_med. |  | `oficial` |
| 25 | `co_dim_dose_frequencia` | `bigint` | não | FK → tb_dim_dose_frequencia | Código do tipo de periodicidade da dose. Campo co_seq_dim_dose_frequencia da tb_dim_dose_frequencia. |  | `oficial` |
| 26 | `co_dim_via_administracao` | `bigint` | não | FK → tb_dim_via_administracao | Código da via de administração da dose. Campo co_seq_dim_via_administracao da tb_dim_via_administracao. |  | `oficial` |
| 27 | `ds_dose` | `character varying(255)` | não |  | Descrição da dose prescrita composta pela quantidade da dose e unidade de medida. |  | `oficial` |
| 28 | `st_dose_unica` | `integer` | não |  | Status que indica se a dose é única (LEDI: doseUnica). |  | `oficial` |
| 29 | `st_uso_continuo` | `integer` | não |  | Status que indica se o medicamento é de uso contínuo (LEDI: usoContinuo). |  | `oficial` |
| 30 | `ds_dose_frequencia` | `character varying(255)` | não |  | Descrição da duração de dias do tratamento (LEDI: doseFrequencia). |  | `oficial` |
| 31 | `qt_dose_frequencia` | `integer` | não |  | Descrição da quantidade de unidades de medicamento que devem ser utilizadas em um período específico definido pelo profissional de saúde (LEDI: doseFrequenciaQuantidade). |  | `oficial` |
| 32 | `qt_duracao_tratamento` | `integer` | não |  | Quantidade de dias, semanas ou meses que o tratamento deve durar (LEDI: duracaoTratamento). |  | `oficial` |
| 33 | `qt_receitada` | `integer` | não |  | Quantidade de medicamentos receitados (LEDI: quantidadeReceitada). |  | `oficial` |
| 34 | `dt_inicio_tratamento` | `date` | não |  | Data de início do tratamento (LEDI: dtInicioTratamento). |  | `oficial` |
| 35 | `qt_dose_manha` | `character varying(25)` | não |  | Quantidade de dose a ser administrada pela manhã (LEDI: qtDoseManha). |  | `oficial` |
| 36 | `qt_dose_tarde` | `character varying(25)` | não |  | Quantidade de dose a ser administrada à tarde (LEDI: qtDoseTarde). |  | `oficial` |
| 37 | `qt_dose_noite` | `character varying(25)` | não |  | Quantidade de dose a ser administrada à noite (LEDI: qtDoseNoite). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
