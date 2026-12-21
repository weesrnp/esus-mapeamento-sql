# tb_fat_atend_odonto_exames

Tipo: tabela  
Grupo: fatos  
Colunas: 36  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atend_odonto_exames só é preenchida quando são processados registros de resultado de exame estruturados feitos em um atendimento odontológico e o atendimento em questão é processado.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atd_odo_exames` | `bigint` | sim | PK | Código de identificação sequencial dos resultado de exame estruturados registrados. |  | `oficial` |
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
| 22 | `co_dim_procedimento_avaliado` | `bigint` | não | FK → tb_dim_procedimento | Código SIGTAP do exame avaliado. Campo co_seq_dim_procedimento da tb_dim_procedimento. |  | `oficial` |
| 23 | `dt_solicitacao` | `date` | não |  | Data de solicitação do exame avaliado (LEDI: dataSolicitacao). |  | `oficial` |
| 24 | `dt_realizacao` | `date` | não |  | Data de realização do exame avaliado (LEDI: dataRealizacao). |  | `oficial` |
| 25 | `dt_resultado` | `date` | não |  | Data de resultado do exame avaliado (LEDI: dataResultado). |  | `oficial` |
| 26 | `nu_resultado_valor` | `double precision` | não |  | Resultado do exame avaliado (LEDI: resultadoExame). |  | `oficial` |
| 27 | `nu_resultado_dia` | `integer` | não |  | Campo preenchido apenas para resultados de exames que possuem os seguintes códigos SIGTAP: 0205020143, 0205020151 e 0205010059 (LEDI: resultadoExame). |  | `oficial` |
| 28 | `nu_resultado_semana` | `integer` | não |  | Campo preenchido apenas para resultados de exames que possuem os seguintes códigos SIGTAP: 0205020143, 0205020151 e 0205010059 (LEDI: resultadoExame). |  | `oficial` |
| 29 | `dt_resultado_data` | `date` | não |  | Campo preenchido apenas para resultados de exames que possuem os seguintes códigos SIGTAP: 0205020143, 0205020151 e 0205010059 (LEDI: resultadoExame). |  | `oficial` |
| 30 | `dt_inicial_atendimento` | `timestamp with time zone` | não |  | Data e hora do início do atendimento no formato "YYYY-MM-DD HH:MM:SS.MMM" (LEDI: dataHoraInicialAtendimento). |  | `oficial` |
| 31 | `co_dim_tipo_atendimento` | `bigint` | não | FK → tb_dim_tipo_atendimento | Código do tipo de atendimento. Campo co_seq_dim_tipo_atendimento da tb_dim_tipo_atendimento. |  | `oficial` |
| 32 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 33 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 34 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 35 | `st_resultado_estruturado` | `integer` | não |  | Indica se o resultado do exame foi registrado de forma estruturada. |  | `oficial` |
| 36 | `co_dim_procedimento_solicitado` | `bigint` | não | FK → tb_dim_procedimento | Código SIGTAP do exame solicitado. Campo co_seq_dim_procedimento da tb_dim_procedimento. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
