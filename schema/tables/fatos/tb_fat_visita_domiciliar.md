# tb_fat_visita_domiciliar

Tipo: tabela  
Grupo: fatos  
Colunas: 75  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_visita_domiciliar é populada sempre que os dados de uma Visita Domiciliar são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_visita_domiciliar` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 6 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 7 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 8 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 9 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 10 | `co_dim_tipo_imovel` | `bigint` | não | FK → tb_dim_tipo_imovel | Código do tipo de imóvel visitado. Campo co_seq_dim_tipo_imovel da tb_dim_tipo_imovel. |  | `oficial` |
| 11 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno da visita. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 12 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo do cidadão visitado. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 13 | `nu_micro_area` | `character varying(3)` | não |  | Número da microárea onde o domicílio está localizado (LEDI: microarea). |  | `oficial` |
| 14 | `nu_peso` | `double precision` | não |  | Peso do cidadão em quilogramas (LEDI: pesoAcompanhamentoNutricional). |  | `oficial` |
| 15 | `nu_altura` | `double precision` | não |  | Altura do cidadão em centímetros (LEDI: alturaAcompanhamentoNutricional). |  | `oficial` |
| 16 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 17 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dtNascimento). |  | `oficial` |
| 18 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária do cidadão visitado. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 19 | `st_visita_compartilhada` | `integer` | não |  | Status que indica se a visita foi realizada de forma compartilhada (LEDI: statusVisitaCompartilhadaOutroProfissional). |  | `oficial` |
| 20 | `st_mot_vis_cad_att` | `integer` | não |  | Indica se o motivo da visita foi atualização/cadastramento (LEDI: motivosVisita). |  | `oficial` |
| 21 | `st_mot_vis_visita_periodica` | `integer` | não |  | Indica se o motivo da visita foi visita periódica (LEDI: motivosVisita). |  | `oficial` |
| 22 | `st_mot_vis_busca_ativa` | `integer` | não |  | Agrupador — indica se alguma opção do grupo Busca ativa foi selecionada. |  | `oficial` |
| 23 | `st_mot_vis_acompanhamento` | `integer` | não |  | Agrupador — indica se alguma opção do grupo Acompanhamento foi selecionada. |  | `oficial` |
| 24 | `st_mot_vis_egresso_internacao` | `integer` | não |  | Indica se o motivo da visita foi egresso de internação (LEDI: motivosVisita). |  | `oficial` |
| 25 | `st_mot_vis_ctrl_ambnte_vetor` | `integer` | não |  | Agrupador — indica se alguma opção do grupo Controle ambiental / vetorial foi selecionada. Até a versão 2.0 esta opção era única; a partir da versão 2.1 passou a ser um agrupador. |  | `oficial` |
| 26 | `st_mot_vis_convte_atvidd_cltva` | `integer` | não |  | Indica se o motivo da visita foi convite para atividade coletiva (LEDI: motivosVisita). |  | `oficial` |
| 27 | `st_mot_vis_orintacao_prevncao` | `integer` | não |  | Indica se o motivo da visita foi orientação/prevenção (LEDI: motivosVisita). |  | `oficial` |
| 28 | `st_mot_vis_outros` | `integer` | não |  | Indica se o motivo da visita foi outros (LEDI: motivosVisita). |  | `oficial` |
| 29 | `st_busca_ativa_consulta` | `integer` | não |  | Indica busca ativa para consulta (LEDI: motivosVisita). |  | `oficial` |
| 30 | `st_busca_ativa_exame` | `integer` | não |  | Indica busca ativa para exame (LEDI: motivosVisita). |  | `oficial` |
| 31 | `st_busca_ativa_vacina` | `integer` | não |  | Indica busca ativa para vacinação (LEDI: motivosVisita). |  | `oficial` |
| 32 | `st_busca_ativa_bolsa_familia` | `integer` | não |  | Indica busca ativa para Bolsa Família (LEDI: motivosVisita). |  | `oficial` |
| 33 | `st_acomp_gestante` | `integer` | não |  | Indica acompanhamento de gestante (LEDI: motivosVisita). |  | `oficial` |
| 34 | `st_acomp_puerpera` | `integer` | não |  | Indica acompanhamento de puérpera (LEDI: motivosVisita). |  | `oficial` |
| 35 | `st_acomp_recem_nascido` | `integer` | não |  | Indica acompanhamento de recém-nascido (LEDI: motivosVisita). |  | `oficial` |
| 36 | `st_acomp_crianca` | `integer` | não |  | Indica acompanhamento de criança (LEDI: motivosVisita). |  | `oficial` |
| 37 | `st_acomp_pessoa_desnutricao` | `integer` | não |  | Indica acompanhamento de pessoa com desnutrição (LEDI: motivosVisita). |  | `oficial` |
| 38 | `st_acomp_pessoa_reabil_deficie` | `integer` | não |  | Indica acompanhamento de pessoa em reabilitação ou com deficiência (LEDI: motivosVisita). |  | `oficial` |
| 39 | `st_acomp_pessoa_hipertensao` | `integer` | não |  | Indica acompanhamento de pessoa com hipertensão arterial (LEDI: motivosVisita). |  | `oficial` |
| 40 | `st_acomp_pessoa_diabetes` | `integer` | não |  | Indica acompanhamento de pessoa com diabetes (LEDI: motivosVisita). |  | `oficial` |
| 41 | `st_acomp_pessoa_asma` | `integer` | não |  | Indica acompanhamento de pessoa com asma (LEDI: motivosVisita). |  | `oficial` |
| 42 | `st_acomp_pessoa_dpoc_enfisema` | `integer` | não |  | Indica acompanhamento de pessoa com DPOC/enfisema (LEDI: motivosVisita). |  | `oficial` |
| 43 | `st_acomp_pessoa_cancer` | `integer` | não |  | Indica acompanhamento de pessoa com câncer (LEDI: motivosVisita). |  | `oficial` |
| 44 | `st_acomp_pessoa_doenca_cronica` | `integer` | não |  | Indica acompanhamento de pessoa com outra doença crônica (LEDI: motivosVisita). |  | `oficial` |
| 45 | `st_acomp_pessoa_hanseniase` | `integer` | não |  | Indica acompanhamento de pessoa com hanseníase (LEDI: motivosVisita). |  | `oficial` |
| 46 | `st_acomp_pessoa_tuberculose` | `integer` | não |  | Indica acompanhamento de pessoa com tuberculose (LEDI: motivosVisita). |  | `oficial` |
| 47 | `st_acomp_sintomaticos_respirat` | `integer` | não |  | Indica acompanhamento de sintomáticos respiratórios (LEDI: motivosVisita). |  | `oficial` |
| 48 | `st_acomp_tabagista` | `integer` | não |  | Indica acompanhamento de tabagista (LEDI: motivosVisita). |  | `oficial` |
| 49 | `st_acomp_domiciliados_acamados` | `integer` | não |  | Indica acompanhamento de domiciliados e acamados (LEDI: motivosVisita). |  | `oficial` |
| 50 | `st_acomp_condi_vulnerab_social` | `integer` | não |  | Indica acompanhamento de pessoa em condição de vulnerabilidade social (LEDI: motivosVisita). |  | `oficial` |
| 51 | `st_acomp_condi_bolsa_familia` | `integer` | não |  | Indica acompanhamento de beneficiário do Bolsa Família (LEDI: motivosVisita). |  | `oficial` |
| 52 | `st_acomp_saude_mental` | `integer` | não |  | Indica acompanhamento de pessoa com problema de saúde mental (LEDI: motivosVisita). |  | `oficial` |
| 53 | `st_acomp_usuario_alcool` | `integer` | não |  | Indica acompanhamento de usuário de álcool (LEDI: motivosVisita). |  | `oficial` |
| 54 | `st_acomp_usuario_outras_drogra` | `integer` | não |  | Indica acompanhamento de usuário de outras drogas (LEDI: motivosVisita). |  | `oficial` |
| 55 | `st_ctrl_amb_vet_acao_educativa` | `integer` | não |  | Indica controle ambiental/vetorial — ação educativa (LEDI: motivosVisita). |  | `oficial` |
| 56 | `st_ctrl_amb_vet_imovel_foco` | `integer` | não |  | Indica controle ambiental/vetorial — imóvel com foco (LEDI: motivosVisita). |  | `oficial` |
| 57 | `st_ctrl_amb_vet_acao_mecanica` | `integer` | não |  | Indica controle ambiental/vetorial — ação mecânica (LEDI: motivosVisita). |  | `oficial` |
| 58 | `st_ctrl_amb_vet_tratamnt_focal` | `integer` | não |  | Indica controle ambiental/vetorial — tratamento focal (LEDI: motivosVisita). |  | `oficial` |
| 59 | `co_dim_desfecho_visita` | `bigint` | não | FK → tb_dim_desfecho_visita | Código do desfecho da visita. Campo co_seq_dim_desfecho_visita da tb_dim_desfecho_visita. |  | `oficial` |
| 60 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 61 | `nu_prontuario` | `character varying(65)` | não |  | Número do prontuário criptografado (LEDI: numProntuario). |  | `oficial` |
| 62 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 63 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 64 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 65 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 66 | `co_dim_tipo_glicemia` | `bigint` | não | FK → tb_dim_tipo_glicemia | Código do tipo de glicemia capilar. Campo co_seq_dim_tipo_glicemia da tb_dim_tipo_glicemia. |  | `oficial` |
| 67 | `nu_medicao_pressao_arterial` | `character varying(20)` | não |  | Pressão arterial do cidadão em mmHg. |  | `oficial` |
| 68 | `nu_medicao_temperatura` | `character varying(20)` | não |  | Temperatura do cidadão em ºC (LEDI: temperatura). |  | `oficial` |
| 69 | `nu_medicao_glicemia` | `character varying(20)` | não |  | Glicemia capilar do cidadão em mg/dL (LEDI: glicemia). |  | `oficial` |
| 70 | `nu_latitude` | `double precision` | não |  | Latitude da localização do domicílio visitado (LEDI: latitude). |  | `oficial` |
| 71 | `nu_longitude` | `double precision` | não |  | Longitude da localização do domicílio visitado (LEDI: longitude). |  | `oficial` |
| 72 | `co_uuid_origem_fcd` | `character varying(96)` | não |  | Armazena o UUID do domicílio que recebeu a visita. Corresponde ao campo nu_uuid_ficha_origem da tb_fat_cad_domiciliar (LEDI: uuidOrigemCadastroDomiciliar). |  | `oficial` |
| 74 | `st_acomp_pessoa_idosa` | `integer` | não |  | Indica acompanhamento de pessoa idosa (LEDI: motivosVisita). |  | `oficial` |
| 75 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa para não informar CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 76 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
