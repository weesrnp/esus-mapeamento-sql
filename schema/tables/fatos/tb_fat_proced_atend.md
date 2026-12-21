# tb_fat_proced_atend

Tipo: tabela  
Grupo: fatos  
Colunas: 44  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_proced_atend é populada quando os dados de um procedimento são processados. Os dados processados nessa tabela se referem apenas a procedimentos individualizados (quando há referência a um cidadão).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_proced_atend` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_fat_procedimento` | `bigint` | não |  | Campo co_seq_fat_procedimento da tb_fat_procedimentos. |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de sáude do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 6 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 7 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 8 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 9 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 10 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 11 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_faixa_turno da tb_dim_turno. |  | `oficial` |
| 12 | `co_dim_local_atendimento` | `bigint` | não | FK → tb_dim_local_atendimento | Código do local de atendimento. Campo co_seq_dim_local_atendimento da tb_dim_local_atendimento. |  | `oficial` |
| 13 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 14 | `st_escuta_inicial` | `integer` | não |  | Status que indica a realização da escuta inicial (LEDI: statusEscutaInicialOrientacao). |  | `oficial` |
| 15 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 16 | `nu_atendimento` | `integer` | não |  | Um modelo de informação pode conter mais de um atendimento esse campo é utilizado para ordenar os atendimentos dentro um mesmo envio. |  | `oficial` |
| 17 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 18 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dtNascimento). |  | `oficial` |
| 19 | `ds_filtro_procedimento` | `character varying(4000)` | não |  | Agrupa todos os procedimentos registrados no atendimento. |  | `oficial` |
| 20 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 21 | `nu_prontuario` | `character varying(65)` | não |  | Número do prontuário criptografado (LEDI: numProntuario). |  | `oficial` |
| 22 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 23 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 24 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 25 | `dt_inicial_atendimento` | `timestamp with time zone` | não |  | Data e hora do início do atendimento no formato "YYYY-MM-DD HH:MM:SS.MMM" (LEDI: dataHoraInicialAtendimento). |  | `oficial` |
| 26 | `dt_final_atendimento` | `timestamp with time zone` | não |  | Data e hora do fim do atendimento no formato "YYYY-MM-DD HH:MM:SS.MMM" (LEDI: dataHoraFinalAtendimento). |  | `oficial` |
| 27 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 28 | `nu_peso` | `double precision` | não |  | Peso do cidadão em quilogramas (LEDI: peso). |  | `oficial` |
| 29 | `nu_altura` | `double precision` | não |  | Altura do cidadão em centímetros (LEDI: altura). |  | `oficial` |
| 30 | `nu_circ_abdominal` | `numeric(6,1)` | não |  | Medida da circunferência abdominal registrada no atendimento (cm). |  | `inferida` |
| 31 | `nu_perim_panturrilha` | `numeric(3,1)` | não |  | Medida do perímetro da panturrilha registrada no atendimento (cm). |  | `inferida` |
| 32 | `nu_pressao_sistolica` | `numeric(3,0)` | não |  | Valor da pressão arterial sistólica aferida no atendimento (mmHg). |  | `inferida` |
| 33 | `nu_pressao_diastolica` | `numeric(3,0)` | não |  | Valor da pressão arterial diastólica aferida no atendimento (mmHg). |  | `inferida` |
| 34 | `nu_freq_respiratoria` | `numeric(3,0)` | não |  | Frequência respiratória aferida no atendimento (irpm). |  | `inferida` |
| 35 | `nu_freq_cardiaca` | `numeric(3,0)` | não |  | Frequência cardíaca aferida no atendimento (bpm). |  | `inferida` |
| 36 | `nu_temperatura` | `numeric(3,1)` | não |  | Temperatura corporal aferida no atendimento (°C). |  | `inferida` |
| 37 | `nu_saturacao_o2` | `numeric(3,0)` | não |  | Saturação periférica de oxigênio (SpO2) aferida no atendimento (%). |  | `inferida` |
| 38 | `nu_perimetro_cefalico` | `numeric(5,2)` | não |  | Perímetro cefálico do cidadão em centímetros (LEDI: perimetroCefalico). |  | `oficial` |
| 39 | `nu_glicemia` | `numeric(3,0)` | não |  | Valor da glicemia capilar aferida no atendimento (mg/dL). |  | `inferida` |
| 40 | `co_dim_tipo_glicemia` | `bigint` | não | FK → tb_dim_tipo_glicemia | Referência à dimensão do tipo/momento de coleta da glicemia (tb_dim_tipo_glicemia.co_seq_dim_tipo_glicemia). |  | `inferida` |
| 41 | `ds_filtro_ciap_plano` | `character varying(4000)` | não |  | Lista delimitada dos códigos CIAP-2 registrados no plano do atendimento para filtro textual. |  | `inferida` |
| 42 | `ds_filtro_ciap_motivo_consulta` | `character varying(4000)` | não |  | Lista delimitada dos códigos CIAP-2 do motivo da consulta para filtro textual. |  | `inferida` |
| 43 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 44 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF (LEDI: stCidadaoNaoPossuiCpf). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
