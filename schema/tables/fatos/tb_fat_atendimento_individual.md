# tb_fat_atendimento_individual

Tipo: tabela  
Grupo: fatos  
Colunas: 89  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atendimento_individual é populada sempre que os dados de um atendimento individual são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atd_ind` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de ficha. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_profissional_1` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 5 | `co_dim_profissional_2` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional auxiliar. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 6 | `co_dim_cbo_1` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 7 | `co_dim_cbo_2` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional auxiliar. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 8 | `co_dim_unidade_saude_1` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 9 | `co_dim_unidade_saude_2` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional auxiliar. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 10 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 11 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional auxiliar. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 12 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 13 | `co_dim_racionalidade_saude` | `bigint` | não | FK → tb_dim_racionalidade_saude | Código da racionalidade em saúde adotada. Campo co_seq_dim_racionalidade_saude da tb_dim_racionalidade_saude. |  | `oficial` |
| 14 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 15 | `nu_atendimento` | `integer` | não |  | Um modelo de informação pode conter mais de um atendimento esse campo é utilizado para ordenar os atendimentos dentro um mesmo envio. |  | `oficial` |
| 16 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 17 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dataNascimento). |  | `oficial` |
| 18 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 19 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 20 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 21 | `co_dim_local_atendimento` | `bigint` | não | FK → tb_dim_local_atendimento | Código do local de atendimento. Campo co_seq_dim_local_atendimento da tb_dim_local_atendimento. |  | `oficial` |
| 22 | `co_dim_tipo_atendimento` | `bigint` | não | FK → tb_dim_tipo_atendimento | Código do tipo de atendimento. Campo co_seq_dim_tipo_atendimento da tb_dim_tipo_atendimento. |  | `oficial` |
| 23 | `nu_peso` | `double precision` | não |  | Peso aferido no atendimento individual (kg). Na regra 5.6.8/6.0.2, peso e altura podem vir em registros diferentes no mesmo dia e contam como uma única medição diária. |  | `campo` |
| 24 | `nu_altura` | `double precision` | não |  | Altura aferida no atendimento individual (cm). Na regra 5.6.8/6.0.2, peso e altura podem vir em registros diferentes no mesmo dia e contam como uma única medição diária. |  | `campo` |
| 25 | `nu_perimetro_cefalico` | `double precision` | não |  | Perímetro cefálico do cidadão em centímetros (LEDI: perimetroCefalico). |  | `oficial` |
| 26 | `st_vacinacao_em_dia` | `integer` | não |  | Status que indica se a vacinação do cidadão está em dia (LEDI: vacinaEmDia). |  | `oficial` |
| 27 | `co_dim_aleitamento` | `bigint` | não | FK → tb_dim_aleitamento | Código do tipo de aleitamento. Campo co_seq_dim_faixa_aleitamento da tb_dim_aleitamento. |  | `oficial` |
| 28 | `co_dim_tempo_dum` | `bigint` | não | FK → tb_dim_tempo | Chave da data da última menstruação (DUM) em formato inteiro YYYYMMDD, referenciando tb_dim_tempo_dum. A coluna dt_dum não existe nesta tabela. | YYYYMMDD; 30001231 = sem DUM | `campo` |
| 29 | `st_gravidez_planejada` | `integer` | não |  | Status que indica se a gravidez é planejada (LEDI: stGravidezPlanejada). |  | `oficial` |
| 30 | `nu_idade_gestacional_semanas` | `integer` | não |  | Idade gestacional em semanas (LEDI: idadeGestacional). |  | `oficial` |
| 31 | `nu_gestas_previas` | `integer` | não |  | Número de gestações prévias (LEDI: nuGestasPrevias). |  | `oficial` |
| 32 | `nu_partos` | `integer` | não |  | Número de partos que a mulher já teve (LEDI: nuPartos). |  | `oficial` |
| 33 | `co_dim_modalidade_ad` | `bigint` | não | FK → tb_dim_modalidade_ad | Código da modalidade AD. Campo co_seq_dim_modalidade_ad da tb_dim_modalidade_ad. |  | `oficial` |
| 34 | `st_ficou_em_observacao` | `integer` | não |  | Status que indica se o cidadão ficou em observação no atendimento (LEDI: ficouEmObservacao). |  | `oficial` |
| 35 | `st_nasf_avaliacao_diagnostico` | `integer` | não |  | Campo legado que indica se a Avaliação/Diagnóstico foi realizada por uma equipe Nasf durante o atendimento, substituído pelo st_emulti_aval_diagnostico a partir da versão 5.5.0 do LEDI. |  | `oficial` |
| 36 | `st_nasf_proce_clin_terapeutico` | `integer` | não |  | Campo legado que indica se Procedimentos Clínicos/Terapêuticos foram realizados por uma equipe Nasf durante o atendimento, substituído pelo st_emulti_proce_clin_terap a partir da versão 5.5.0 do LEDI. |  | `oficial` |
| 37 | `st_nasf_prescricao_terapeutica` | `integer` | não |  | Campo legado que indica se a Prescrição Terapêutica foi realizada por uma equipe Nasf durante o atendimento, substituído pelo st_emulti_presc_terapeutica a partir da versão 5.5.0 do LEDI. |  | `oficial` |
| 38 | `st_conduta_consulta_agendada` | `integer` | não |  | Status que indica a conduta "Retorno para consulta agendada" (LEDI: condutas). |  | `oficial` |
| 39 | `st_conduta_cuidd_conti_program` | `integer` | não |  | Status que indica a conduta "Retorno para consulta programada / cuidado continuado" (LEDI: condutas). |  | `oficial` |
| 40 | `st_conduta_agendamento_grupos` | `integer` | não |  | Status que indica a conduta "Agendamento para grupos" (LEDI: condutas). |  | `oficial` |
| 41 | `st_conduta_agendamento_nasf` | `integer` | não |  | Status que indica a conduta "Agendamento para eMulti" (LEDI: condutas). |  | `oficial` |
| 42 | `st_conduta_alta_episodio` | `integer` | não |  | Status que indica a conduta "Alta do episódio" (LEDI: condutas). |  | `oficial` |
| 43 | `st_encaminhamento_interno_dia` | `integer` | não |  | Status que indica o encaminhamento onde cidadão foi reinserido na lista de atendimento (LEDI: Encaminhamentos). |  | `oficial` |
| 44 | `st_encaminhamento_serv_special` | `integer` | não |  | Status que indica o encaminhamento para "Serviço especializado" (LEDI: Encaminhamentos). |  | `oficial` |
| 45 | `st_encaminhamento_caps` | `integer` | não |  | Status que indica o encaminhamento para "CAPS" (LEDI: Encaminhamentos). |  | `oficial` |
| 46 | `st_encaminhamento_intern_hospi` | `integer` | não |  | Status que indica o encaminhamento para "Internação hospitalar" (LEDI: Encaminhamentos). |  | `oficial` |
| 47 | `st_encaminhamento_urgencia` | `integer` | não |  | Status que indica o encaminhamento para "Urgência" (LEDI: Encaminhamentos). |  | `oficial` |
| 48 | `st_encaminhamento_servico_ad` | `integer` | não |  | Status que indica o encaminhamento para "Serviço de Atenção Domiciliar" (LEDI: Encaminhamentos). |  | `oficial` |
| 49 | `st_encaminhamento_intersetoria` | `integer` | não |  | Status que indica o encaminhamento para "Intersetorial" (LEDI: Encaminhamentos). |  | `oficial` |
| 50 | `ds_filtro_cids` | `character varying(4000)` | não |  | Agrupa todas as CID 10 registradas no atendimento (LEDI: cid10). |  | `oficial` |
| 51 | `ds_filtro_ciaps` | `character varying(4000)` | não |  | Lista delimitada por barra vertical (\|) com os códigos CIAP-2 registrados no atendimento para filtro rápido. |  | `oficial` |
| 52 | `ds_filtro_proced_avaliados` | `character varying(4000)` | não |  | Agrupa todos os resultados de exames registrados no atendimento. |  | `oficial` |
| 53 | `ds_filtro_proced_solicitados` | `character varying(4000)` | não |  | Agrupa todas as solicitações de exames registradas no atendimento. |  | `oficial` |
| 54 | `nu_prontuario` | `character varying(65)` | não |  | Número do prontuário criptografado (LEDI: numeroProntuario). |  | `oficial` |
| 55 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 56 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 57 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 58 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 59 | `dt_inicial_atendimento` | `timestamp with time zone` | não |  | Data e hora do início do atendimento no formato "YYYY-MM-DD HH:MM:SS.MMM" (LEDI: dataHoraInicialAtendimento). |  | `oficial` |
| 60 | `dt_final_atendimento` | `timestamp with time zone` | não |  | Data e hora do fim do atendimento no formato "YYYY-MM-DD HH:MM:SS.MMM" (LEDI: dataHoraFinalAtendimento). |  | `oficial` |
| 61 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 62 | `st_conduta_manter_observacao` | `integer` | sim |  | Status que indica a conduta automática de manter o cidadão em observação (LEDI: condutas). |  | `oficial` |
| 63 | `co_dim_prof_finalizador_obs` | `bigint` | sim | FK → tb_dim_profissional | Código do profissional finalizador do atendimento de observação. Campo co_seq_dim_prof_finalizador_obs da tb_dim_prof_finalizador_obs. |  | `oficial` |
| 64 | `co_dim_cbo_finalizador_obs` | `bigint` | sim | FK → tb_dim_cbo | Código do CBO do profissional finalizador do atendimento de observação. Campo co_seq_dim_cbo_finalizador_obs da tb_dim_cbo_finalizador_obs. |  | `oficial` |
| 65 | `co_dim_ubs_finalizador_obs` | `bigint` | sim | FK → tb_dim_unidade_saude | Código do unidade de saúde do profissional finalizador do atendimento de observação. Campo co_seq_dim_ubs_finalizador_obs da tb_dim_ubs_finalizador_obs. |  | `oficial` |
| 66 | `co_dim_equipe_finalizador_obs` | `bigint` | sim | FK → tb_dim_equipe | Código da equipe do profissional finalizador do atendimento de observação. Campo co_seq_dim_equipe_finalizador_obs da tb_dim_equipe_finalizador_obs. |  | `oficial` |
| 67 | `co_dim_tp_particip_cidadao` | `bigint` | sim | FK → tb_dim_tipo_participacao_atend | Código do tipo de participação do cidadão. Campo co_seq_dim_tp_particip_cidadao da tb_dim_tp_particip_cidadao. |  | `oficial` |
| 68 | `co_dim_tp_particip_prof_conv` | `bigint` | sim | FK → tb_dim_tipo_participacao_atend | Código do tipo de participação do profissional convidado. Campo co_seq_dim_tp_particip_prof_conv da tb_dim_tp_particip_prof_conv. |  | `oficial` |
| 69 | `st_conduta_agendamento_emulti` | `integer` | não |  | Status que indica a conduta "Agendamento para eMulti" (LEDI: condutas). |  | `oficial` |
| 70 | `st_nasf` | `integer` | sim |  | Indica se o tipo de atendimento foi preenchido em uma versão que continha a antiga estrutura Núcleo de Apoio a Saúde da Família (NASF) |  | `oficial` |
| 71 | `nu_circ_abdominal` | `numeric(6,1)` | não |  | Medida da circunferência abdominal registrada no atendimento (cm). |  | `inferida` |
| 72 | `nu_perim_panturrilha` | `numeric(3,1)` | não |  | Medida do perímetro da panturrilha registrada no atendimento (cm). |  | `inferida` |
| 73 | `nu_pressao_sistolica` | `numeric(3,0)` | não |  | Valor da pressão arterial sistólica aferida no atendimento (mmHg). |  | `inferida` |
| 74 | `nu_pressao_diastolica` | `numeric(3,0)` | não |  | Valor da pressão arterial diastólica aferida no atendimento (mmHg). |  | `inferida` |
| 75 | `nu_freq_respiratoria` | `numeric(3,0)` | não |  | Frequência respiratória aferida no atendimento (irpm). |  | `inferida` |
| 76 | `nu_freq_cardiaca` | `numeric(3,0)` | não |  | Frequência cardíaca aferida no atendimento (bpm). |  | `inferida` |
| 77 | `nu_temperatura` | `numeric(3,1)` | não |  | Temperatura corporal aferida no atendimento (°C). |  | `inferida` |
| 78 | `nu_saturacao_o2` | `numeric(3,0)` | não |  | Saturação periférica de oxigênio (SpO2) aferida no atendimento (%). |  | `inferida` |
| 79 | `nu_glicemia` | `numeric(3,0)` | não |  | Valor da glicemia capilar aferida no atendimento (mg/dL). |  | `inferida` |
| 80 | `co_dim_tipo_glicemia` | `bigint` | não | FK → tb_dim_tipo_glicemia | Código do tipo de glicemia. Campo co_seq_dim_tipo_glicemia da tb_dim_tipo_glicemia. |  | `oficial` |
| 81 | `st_mchat_preenchido` | `integer` | não |  | Indica se o M-CHAT foi preenchido no atendimento. |  | `oficial` |
| 82 | `nu_mchat_pontuacao` | `integer` | não |  | Pontuação obtida no M-CHAT. |  | `oficial` |
| 83 | `co_mchat_risco` | `bigint` | sim |  | Classificação de risco do M-CHAT (Checklist para Autismo em Crianças) |  | `oficial` |
| 84 | `nu_mchat_rf_pontuacao` | `integer` | não |  | Pontuação obtida no M-CHAT-RF. |  | `oficial` |
| 85 | `co_mchat_rf_risco` | `bigint` | sim |  | Classificação de risco do M-CHAT-RF (Checklist para Autismo em Crianças — Revisado com Seguimento) |  | `oficial` |
| 86 | `ds_filtro_ciap_plano` | `character varying(4000)` | não |  | Agrupa as CIAPs registradas no plano do atendimento. |  | `oficial` |
| 87 | `ds_filtro_ciap_motivo_consulta` | `character varying(4000)` | não |  | Agrupa as CIAPs registradas como motivo de consulta no atendimento. |  | `oficial` |
| 88 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 89 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF (LEDI: stCidadaoNaoPossuiCpf). |  | `oficial` |

Referenciada por: `tb_fat_atd_ind_encaminhamentos`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
