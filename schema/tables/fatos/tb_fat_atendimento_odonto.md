# tb_fat_atendimento_odonto

Tipo: tabela  
Grupo: fatos  
Colunas: 83  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atendimento_odonto é populada sempre que os dados de um atendimento odontológico são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atd_odnt` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de ficha. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 3 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 4 | `co_dim_profissional_1` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 5 | `co_dim_profissional_2` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional auxiliar. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 6 | `co_dim_cbo_1` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 7 | `co_dim_cbo_2` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional auxiliar. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 8 | `co_dim_unidade_saude_1` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 9 | `co_dim_unidade_saude_2` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional auxiliar. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 10 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 11 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional auxiliar. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 12 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 13 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 14 | `nu_atendimento` | `integer` | não |  | Um modelo de informação pode conter mais de um atendimento esse campo é utilizado para ordenar os atendimentos dentro um mesmo envio. |  | `oficial` |
| 15 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 16 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dtNascimento). |  | `oficial` |
| 17 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 18 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 19 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 20 | `co_dim_local_atendimento` | `bigint` | não | FK → tb_dim_local_atendimento | Código do local de atendimento. Campo co_seq_dim_local_atendimento da tb_dim_local_atendimento. |  | `oficial` |
| 21 | `st_paciente_necessidades_espec` | `integer` | não |  | Indica se o atendimento é a pessoa com necessidades especiais (LEDI: necessidadesEspeciais). |  | `oficial` |
| 22 | `st_gestante` | `integer` | não |  | Indica se o atendimento é a pessoa gestante. |  | `oficial` |
| 23 | `co_dim_tipo_atendimento` | `bigint` | não | FK → tb_dim_tipo_atendimento | Código do tipo de atendimento. Campo co_seq_dim_tipo_atendimento da tb_dim_tipo_atendimento. |  | `oficial` |
| 24 | `co_dim_tipo_consulta` | `bigint` | não | FK → tb_dim_tipo_consulta_odonto | Código do tipo de atendimento. Campo co_seq_dim_tipo_cnsulta_odonto da tb_dim_tipo_consulta_odonto. |  | `oficial` |
| 25 | `st_vigil_abscesso_dentoalveola` | `integer` | não |  | Indica ação de vigilância em saúde bucal por abscesso dentoalveolar (LEDI: tiposVigilanciaSaudeBucal). |  | `oficial` |
| 26 | `st_vigil_alterac_tecidos_moles` | `integer` | não |  | Indica ação de vigilância em saúde bucal por alteração em tecidos moles (LEDI: tiposVigilanciaSaudeBucal). |  | `oficial` |
| 27 | `st_vigil_dor_dente` | `integer` | não |  | Indica ação de vigilância em saúde bucal por dor de dente (LEDI: tiposVigilanciaSaudeBucal). |  | `oficial` |
| 28 | `st_vigil_fendas_fissuras_labio` | `integer` | não |  | Indica ação de vigilância em saúde bucal por fendas ou fissuras lábio palatais (LEDI: tiposVigilanciaSaudeBucal). |  | `oficial` |
| 29 | `st_vigil_fluorose_dentaria` | `integer` | não |  | Indica ação de vigilância em saúde bucal por fluorose dentária moderada ou severa (LEDI: tiposVigilanciaSaudeBucal). |  | `oficial` |
| 30 | `st_vigil_traumat_dentoalveolar` | `integer` | não |  | Indica ação de vigilância em saúde bucal por traumatismo dentoalveolar (LEDI: tiposVigilanciaSaudeBucal). |  | `oficial` |
| 31 | `st_vigil_nao_identificado` | `integer` | não |  | Indica ação de vigilância em saúde bucal por motivo não identificado (LEDI: tiposVigilanciaSaudeBucal). |  | `oficial` |
| 32 | `st_fornecimento_escova_dental` | `integer` | não |  | Indica se foi realizado o fornecimento de escova dental (LEDI: tiposFornecimOdonto). |  | `oficial` |
| 33 | `st_fornecimento_creme_dental` | `integer` | não |  | Indica se foi realizado o fornecimento de creme dental (LEDI: tiposFornecimOdonto). |  | `oficial` |
| 34 | `st_fornecimento_fio_dental` | `integer` | não |  | Indica se foi realizado o fornecimento de fio dental (LEDI: tiposFornecimOdonto). |  | `oficial` |
| 35 | `st_conduta_consulta_agendada` | `integer` | não |  | Indica a conduta "Retorno para consulta agendada" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 36 | `st_conduta_outros_profissio_ab` | `integer` | não |  | Indica a conduta "Agendamento para outros profissionais AB" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 37 | `st_conduta_agendamento_nasf` | `integer` | não |  | Indica a conduta "Agendamento para eMulti" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 38 | `st_conduta_agendamento_grupos` | `integer` | não |  | Indica a conduta "Agendamento para grupos" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 39 | `st_conduta_alta_episodio` | `integer` | não |  | Indica a conduta "Alta do episódio" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 40 | `st_conduta_tratamento_concluid` | `integer` | não |  | Indica a conduta "Tratamento concluído" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 41 | `st_encaminhamento_necess_espec` | `integer` | não |  | Indica o encaminhamento "Atendimento à pacientes com necessidades especiais" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 42 | `st_encaminhamento_cirurgia_bmf` | `integer` | não |  | Indica o encaminhamento "Cirurgia BMF" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 43 | `st_encaminhamento_endodontia` | `integer` | não |  | Indica o encaminhamento "Endodontia" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 44 | `st_encaminhamento_estomatologi` | `integer` | não |  | Indica o encaminhamento "Estomatologia" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 45 | `st_encaminhamento_implantodont` | `integer` | não |  | Indica o encaminhamento "Implantodontia" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 46 | `st_encaminhamento_odontopediat` | `integer` | não |  | Indica o encaminhamento "Odontopediatria" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 47 | `st_encaminhamento_ortod_ortop` | `integer` | não |  | Indica o encaminhamento "Ortodontia / Ortopedia" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 48 | `st_encaminhamento_periodontia` | `integer` | não |  | Indica o encaminhamento "Periodontia" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 49 | `st_encaminhamento_protese_dent` | `integer` | não |  | Indica o encaminhamento "Prótese dentária" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 50 | `st_encaminhamento_radiologia` | `integer` | não |  | Indica o encaminhamento "Radiologia" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 51 | `st_encaminhamento_outros` | `integer` | não |  | Indica o encaminhamento "Outros" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 52 | `st_encaminhamento_nao_aplica` | `integer` | não |  | Indica que o encaminhamento não se aplica ao atendimento odontológico. |  | `inferida` |
| 53 | `ds_filtro_cids` | `character varying(4000)` | não |  | Agrupa todos as CID 10 registradas na Avaliação do atendimento. |  | `oficial` |
| 54 | `ds_filtro_ciaps` | `character varying(4000)` | não |  | Agrupa todas as CIAPs registradas na Avaliação do atendimento. |  | `oficial` |
| 55 | `ds_filtro_procedimentos` | `character varying(4000)` | não |  | Agrupa todos os procedimentos registrados no atendimento. |  | `oficial` |
| 56 | `nu_prontuario` | `character varying(65)` | não |  | Número do prontuário criptografado (LEDI: numProntuario). |  | `oficial` |
| 57 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 58 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 59 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 60 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 61 | `dt_inicial_atendimento` | `timestamp with time zone` | não |  | Data e hora do início do atendimento no formato "YYYY-MM-DD HH:MM:SS.MMM" (LEDI: dataHoraInicialAtendimento). |  | `oficial` |
| 62 | `dt_final_atendimento` | `timestamp with time zone` | não |  | Data e hora do fim do atendimento no formato "YYYY-MM-DD HH:MM:SS.MMM" (LEDI: dataHoraFinalAtendimento). |  | `oficial` |
| 63 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 64 | `nu_peso` | `double precision` | não |  | Peso do cidadão em quilogramas (LEDI: peso). |  | `oficial` |
| 65 | `nu_altura` | `double precision` | não |  | Altura do cidadão em centímetros (LEDI: altura). |  | `oficial` |
| 66 | `co_dim_tp_particip_cidadao` | `bigint` | sim | FK → tb_dim_tipo_participacao_atend | Código do tipo de participação do cidadão. Campo co_seq_dim_tp_particip_atend da tb_dim_tp_participacao_atend. |  | `oficial` |
| 67 | `co_dim_tp_particip_prof_conv` | `bigint` | sim | FK → tb_dim_tipo_participacao_atend | Código do tipo de participação do profissional convidado. Campo co_seq_dim_tp_particip_atend da tb_dim_tp_participacao_atend. |  | `oficial` |
| 68 | `st_conduta_agendamento_emulti` | `integer` | não |  | Indica a conduta "Agendamento para eMulti" (LEDI: tiposEncamOdonto). |  | `oficial` |
| 69 | `nu_circ_abdominal` | `numeric(6,1)` | não |  | Medida da circunferência abdominal registrada no atendimento (cm). |  | `inferida` |
| 70 | `nu_perim_panturrilha` | `numeric(3,1)` | não |  | Medida do perímetro da panturrilha registrada no atendimento (cm). |  | `inferida` |
| 71 | `nu_pressao_sistolica` | `numeric(3,0)` | não |  | Valor da pressão arterial sistólica aferida no atendimento (mmHg). |  | `inferida` |
| 72 | `nu_pressao_diastolica` | `numeric(3,0)` | não |  | Valor da pressão arterial diastólica aferida no atendimento (mmHg). |  | `inferida` |
| 73 | `nu_freq_respiratoria` | `numeric(3,0)` | não |  | Frequência respiratória aferida no atendimento (irpm). |  | `inferida` |
| 74 | `nu_freq_cardiaca` | `numeric(3,0)` | não |  | Frequência cardíaca aferida no atendimento (bpm). |  | `inferida` |
| 75 | `nu_temperatura` | `numeric(3,1)` | não |  | Temperatura corporal aferida no atendimento (°C). |  | `inferida` |
| 76 | `nu_saturacao_o2` | `numeric(3,0)` | não |  | Saturação periférica de oxigênio (SpO2) aferida no atendimento (%). |  | `inferida` |
| 77 | `nu_perimetro_cefalico` | `numeric(5,2)` | não |  | Medida do perímetro cefálico registrada no atendimento (cm). |  | `inferida` |
| 78 | `nu_glicemia` | `numeric(3,0)` | não |  | Valor da glicemia capilar aferida no atendimento (mg/dL). |  | `inferida` |
| 79 | `co_dim_tipo_glicemia` | `bigint` | não | FK → tb_dim_tipo_glicemia | Referência à dimensão do tipo/momento de coleta da glicemia (tb_dim_tipo_glicemia.co_seq_dim_tipo_glicemia). |  | `inferida` |
| 80 | `ds_filtro_proced_avaliados` | `character varying(4000)` | não |  | Lista delimitada dos códigos de procedimentos avaliados no atendimento odontológico para filtro textual. |  | `inferida` |
| 81 | `ds_filtro_proced_solicitados` | `character varying(4000)` | não |  | Lista delimitada dos códigos de procedimentos solicitados no atendimento odontológico para filtro textual. |  | `inferida` |
| 82 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 83 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF (LEDI: stCidadaoNaoPossuiCpf). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
