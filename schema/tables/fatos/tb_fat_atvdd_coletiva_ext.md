# tb_fat_atvdd_coletiva_ext

Tipo: tabela  
Grupo: fatos  
Colunas: 69  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atvdd_coletiva_ext é populada quando o tipo de atividade processada corresponde a uma ação de saúde com usuários. Cada registro armazena os públicos-alvo, temas para saúde e práticas em saúde selecionados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atvdd_cltv_ext` | `bigint` | sim | PK | Código de identificação sequencial da atividade coletiva em saúde. |  | `oficial` |
| 2 | `co_fat_atividade_coletiva` | `bigint` | não |  | Campo co_seq_fat_atividade_coletiva da tb_fat_atividade_coletiva. |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 6 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 7 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 8 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 9 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 10 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno em que a atividade foi realizada. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 11 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 12 | `co_dim_tipo_atividade` | `bigint` | não | FK → tb_dim_tipo_atividade | Código do tipo de atividade. Campo co_seq_dim_tipo_atividade da tb_dim_tipo_atividade. |  | `oficial` |
| 13 | `st_pblc_alvo_comunidade_geral` | `integer` | não |  | Indica público-alvo: comunidade em geral (LEDI: publicoAlvo). |  | `oficial` |
| 14 | `st_pblc_alvo_crianca_0_3_anos` | `integer` | não |  | Indica público-alvo: criança de 0 a 3 anos (LEDI: publicoAlvo). |  | `oficial` |
| 15 | `st_pblc_alvo_crianca_4_5_anos` | `integer` | não |  | Indica público-alvo: criança de 4 a 5 anos (LEDI: publicoAlvo). |  | `oficial` |
| 16 | `st_pblc_alvo_crianca_6_11_anos` | `integer` | não |  | Indica público-alvo: criança de 6 a 11 anos (LEDI: publicoAlvo). |  | `oficial` |
| 17 | `st_pblc_alvo_adolescente` | `integer` | não |  | Indica público-alvo: adolescente (LEDI: publicoAlvo). |  | `oficial` |
| 18 | `st_pblc_alvo_mulher` | `integer` | não |  | Indica público-alvo: mulher (LEDI: publicoAlvo). |  | `oficial` |
| 19 | `st_pblc_alvo_gestante` | `integer` | não |  | Indica público-alvo: gestante (LEDI: publicoAlvo). |  | `oficial` |
| 20 | `st_pblc_alvo_homem` | `integer` | não |  | Indica público-alvo: homem (LEDI: publicoAlvo). |  | `oficial` |
| 21 | `st_pblc_alvo_familiares` | `integer` | não |  | Indica público-alvo: familiares (LEDI: publicoAlvo). |  | `oficial` |
| 22 | `st_pblc_alvo_idoso` | `integer` | não |  | Indica público-alvo: idoso (LEDI: publicoAlvo). |  | `oficial` |
| 23 | `st_pblc_alvo_pessoa_doen_croni` | `integer` | não |  | Indica público-alvo: pessoa com doença crônica (LEDI: publicoAlvo). |  | `oficial` |
| 24 | `st_pblc_alvo_usuario_tabaco` | `integer` | não |  | Indica público-alvo: usuário de tabaco (LEDI: publicoAlvo). |  | `oficial` |
| 25 | `st_pblc_alvo_usuario_alcool` | `integer` | não |  | Indica público-alvo: usuário de álcool (LEDI: publicoAlvo). |  | `oficial` |
| 26 | `st_pblc_alvo_usuario_outr_drog` | `integer` | não |  | Indica público-alvo: usuário de outras drogas (LEDI: publicoAlvo). |  | `oficial` |
| 27 | `st_pblc_alvo_pes_sofr_trtm_men` | `integer` | não |  | Indica público-alvo: pessoa que sofre com transtorno mental (LEDI: publicoAlvo). |  | `oficial` |
| 28 | `st_pblc_alvo_profiss_educacao` | `integer` | não |  | Indica público-alvo: profissional de educação (LEDI: publicoAlvo). |  | `oficial` |
| 29 | `st_pblc_alvo_outros` | `integer` | não |  | Indica público-alvo: outros (LEDI: publicoAlvo). |  | `oficial` |
| 30 | `st_tema_saude_comb_aedes_aegyp` | `integer` | não |  | Indica tema para saúde: combate ao Aedes aegypti (LEDI: temasParaSaude). |  | `oficial` |
| 31 | `st_tema_saude_agravos_negligen` | `integer` | não |  | Indica tema para saúde: agravos negligenciados (LEDI: temasParaSaude). |  | `oficial` |
| 32 | `st_tema_saude_aliment_saudavel` | `integer` | não |  | Indica tema para saúde: alimentação saudável (LEDI: temasParaSaude). |  | `oficial` |
| 33 | `st_tema_saude_pess_doenc_croni` | `integer` | não |  | Indica tema para saúde: pessoa com doenças crônicas (LEDI: temasParaSaude). |  | `oficial` |
| 34 | `st_tema_saude_cidad_dirt_human` | `integer` | não |  | Indica tema para saúde: cidadania e direitos humanos (LEDI: temasParaSaude). |  | `oficial` |
| 35 | `st_tema_saude_dependen_quimica` | `integer` | não |  | Indica tema para saúde: dependência química (LEDI: temasParaSaude). |  | `oficial` |
| 36 | `st_tema_saude_envelhecimento` | `integer` | não |  | Indica tema para saúde: envelhecimento (LEDI: temasParaSaude). |  | `oficial` |
| 37 | `st_tema_saude_pant_medic_fitot` | `integer` | não |  | Indica tema para saúde: plantas medicinais/fitoterapia (LEDI: temasParaSaude). |  | `oficial` |
| 38 | `st_tema_saude_preven_violencia` | `integer` | não |  | Indica tema para saúde: prevenção da violência (LEDI: temasParaSaude). |  | `oficial` |
| 39 | `st_tema_saude_saude_ambiental` | `integer` | não |  | Indica tema para saúde: saúde ambiental (LEDI: temasParaSaude). |  | `oficial` |
| 40 | `st_tema_saude_saude_bucal` | `integer` | não |  | Indica tema para saúde: saúde bucal (LEDI: temasParaSaude). |  | `oficial` |
| 41 | `st_tema_saude_saude_trabalhad` | `integer` | não |  | Indica tema para saúde: saúde do trabalhador (LEDI: temasParaSaude). |  | `oficial` |
| 42 | `st_tema_saude_saude_mental` | `integer` | não |  | Indica tema para saúde: saúde mental (LEDI: temasParaSaude). |  | `oficial` |
| 43 | `st_tema_saude_saude_sex_repro` | `integer` | não |  | Indica tema para saúde: saúde sexual e reprodutiva (LEDI: temasParaSaude). |  | `oficial` |
| 44 | `st_tema_saude_seman_saud_esco` | `integer` | não |  | Indica tema para saúde: semana saúde na escola (LEDI: temasParaSaude). |  | `oficial` |
| 45 | `st_tema_saude_outros` | `integer` | não |  | Indica tema para saúde: outros (LEDI: temasParaSaude). |  | `oficial` |
| 46 | `st_prat_saude_antropometria` | `integer` | não |  | Indica prática em saúde: antropometria (LEDI: praticasEmSaude). |  | `oficial` |
| 47 | `st_prat_saude_aplic_topi_fluor` | `integer` | não |  | Indica prática em saúde: aplicação tópica de flúor (LEDI: praticasEmSaude). |  | `oficial` |
| 48 | `st_prat_saude_desenv_linguagem` | `integer` | não |  | Indica prática em saúde: teste de desenvolvimento de linguagem (LEDI: praticasEmSaude). |  | `oficial` |
| 49 | `st_prat_saude_escov_supervisio` | `integer` | não |  | Indica prática em saúde: escovação dental supervisionada (LEDI: praticasEmSaude). |  | `oficial` |
| 50 | `st_prat_saude_prt_corp_atv_fis` | `integer` | não |  | Indica prática em saúde: prática corporal / atividade física (LEDI: praticasEmSaude). |  | `oficial` |
| 51 | `st_prat_saude_pnct_1` | `integer` | não |  | Indica prática em saúde: PNCT 1ª consulta (LEDI: praticasEmSaude). |  | `oficial` |
| 52 | `st_prat_saude_pnct_2` | `integer` | não |  | Indica prática em saúde: PNCT consultas de acompanhamento (LEDI: praticasEmSaude). |  | `oficial` |
| 53 | `st_prat_saude_pnct_3` | `integer` | não |  | Indica prática em saúde: PNCT consulta de desfecho (LEDI: praticasEmSaude). |  | `oficial` |
| 54 | `st_prat_saude_pnct_4` | `integer` | não |  | Indica prática em saúde: PNCT abordagem intensiva (LEDI: praticasEmSaude). |  | `oficial` |
| 55 | `st_prat_saude_saude_auditiva` | `integer` | não |  | Indica prática em saúde: saúde auditiva (LEDI: praticasEmSaude). |  | `oficial` |
| 56 | `st_prat_saude_saude_ocular` | `integer` | não |  | Indica prática em saúde: saúde ocular (LEDI: praticasEmSaude). |  | `oficial` |
| 57 | `st_prat_saude_situacao_vacinal` | `integer` | não |  | Indica prática em saúde: verificação de situação vacinal (LEDI: praticasEmSaude). |  | `oficial` |
| 58 | `st_prat_saude_outras` | `integer` | não |  | Indica prática em saúde: outras (LEDI: praticasEmSaude). |  | `oficial` |
| 59 | `st_prat_saude_outro_procedimen` | `integer` | não |  | Indica prática em saúde: outro procedimento (referencia co_dim_procedimento) (LEDI: praticasEmSaude). |  | `oficial` |
| 60 | `co_dim_procedimento` | `bigint` | não | FK → tb_dim_procedimento | Código do procedimento SIGTAP vinculado à prática em saúde. Campo co_seq_dim_procedimento da tb_dim_procedimento. |  | `oficial` |
| 61 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. |  | `oficial` |
| 62 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 63 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 64 | `st_tema_saude_amamentacao` | `integer` | não |  | Indica tema para saúde: amamentação (LEDI: temasParaSaude). |  | `oficial` |
| 65 | `st_tema_saude_intro_alimentar` | `integer` | não |  | Indica tema para saúde: introdução alimentar (LEDI: temasParaSaude). |  | `oficial` |
| 66 | `st_pblc_alvo_adol_socioed_aber` | `integer` | não |  | Indica se o público-alvo da atividade coletiva inclui adolescentes em medida socioeducativa em meio aberto. |  | `inferida` |
| 67 | `st_pblc_alvo_adol_socioed_fech` | `integer` | não |  | Indica se o público-alvo da atividade coletiva inclui adolescentes em medida socioeducativa em meio fechado. |  | `inferida` |
| 68 | `st_prat_saude_fornec_kit_bucal` | `integer` | não |  | Indica prática em saúde: fornecimento de kit bucal (LEDI: praticasEmSaude). |  | `oficial` |
| 69 | `st_prat_saude_pnct_manutencao` | `integer` | não |  | Indica prática em saúde: PNCT manutenção (LEDI: praticasEmSaude). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
