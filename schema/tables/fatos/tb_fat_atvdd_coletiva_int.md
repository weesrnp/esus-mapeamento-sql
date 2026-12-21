# tb_fat_atvdd_coletiva_int

Tipo: tabela  
Grupo: fatos  
Colunas: 41  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atvdd_coletiva_int é populada quando o tipo de atividade processada corresponde a uma reunião de equipe. Cada registro armazena os temas para reunião e os temas para saúde selecionados nesta modalidade.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atvdd_cltv_int` | `bigint` | sim | PK | Código de identificação sequencial da atividade em reunião. |  | `oficial` |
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
| 13 | `st_tema_reuniao_quest_adm_func` | `integer` | não |  | Indica tema de reunião: questões administrativas/funcionamento (LEDI: temasParaReuniao). |  | `oficial` |
| 14 | `st_tema_reuniao_processo_traba` | `integer` | não |  | Indica tema de reunião: processo de trabalho (LEDI: temasParaReuniao). |  | `oficial` |
| 15 | `st_tema_reuniao_diag_monit_ter` | `integer` | não |  | Indica tema de reunião: diagnóstico e monitoramento do território (LEDI: temasParaReuniao). |  | `oficial` |
| 16 | `st_tema_reuniao_plan_monit_equ` | `integer` | não |  | Indica tema de reunião: planejamento e monitoramento das ações da equipe (LEDI: temasParaReuniao). |  | `oficial` |
| 17 | `st_tema_reuniao_disc_proj_tera` | `integer` | não |  | Indica tema de reunião: discussão de caso/projeto terapêutico singular (LEDI: temasParaReuniao). |  | `oficial` |
| 18 | `st_tema_reuniao_educa_permanen` | `integer` | não |  | Indica tema de reunião: educação permanente (LEDI: temasParaReuniao). |  | `oficial` |
| 19 | `st_tema_reuniao_outros` | `integer` | não |  | Indica tema de reunião: outros (LEDI: temasParaReuniao). |  | `oficial` |
| 20 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. |  | `oficial` |
| 21 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 22 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 23 | `st_tema_saude_comb_aedes_aegyp` | `integer` | não |  | Indica tema para saúde: combate ao Aedes aegypti (LEDI: temasParaSaude). |  | `oficial` |
| 24 | `st_tema_saude_agravos_negligen` | `integer` | não |  | Indica tema para saúde: agravos negligenciados (LEDI: temasParaSaude). |  | `oficial` |
| 25 | `st_tema_saude_aliment_saudavel` | `integer` | não |  | Indica tema para saúde: alimentação saudável (LEDI: temasParaSaude). |  | `oficial` |
| 26 | `st_tema_saude_pess_doenc_croni` | `integer` | não |  | Indica tema para saúde: pessoa com doenças crônicas (LEDI: temasParaSaude). |  | `oficial` |
| 27 | `st_tema_saude_cidad_dirt_human` | `integer` | não |  | Indica tema para saúde: cidadania e direitos humanos (LEDI: temasParaSaude). |  | `oficial` |
| 28 | `st_tema_saude_dependen_quimica` | `integer` | não |  | Indica tema para saúde: dependência química (LEDI: temasParaSaude). |  | `oficial` |
| 29 | `st_tema_saude_envelhecimento` | `integer` | não |  | Indica tema para saúde: envelhecimento (LEDI: temasParaSaude). |  | `oficial` |
| 30 | `st_tema_saude_pant_medic_fitot` | `integer` | não |  | Indica tema para saúde: plantas medicinais/fitoterapia (LEDI: temasParaSaude). |  | `oficial` |
| 31 | `st_tema_saude_preven_violencia` | `integer` | não |  | Indica tema para saúde: prevenção da violência (LEDI: temasParaSaude). |  | `oficial` |
| 32 | `st_tema_saude_saude_ambiental` | `integer` | não |  | Indica tema para saúde: saúde ambiental (LEDI: temasParaSaude). |  | `oficial` |
| 33 | `st_tema_saude_saude_bucal` | `integer` | não |  | Indica tema para saúde: saúde bucal (LEDI: temasParaSaude). |  | `oficial` |
| 34 | `st_tema_saude_saude_trabalhad` | `integer` | não |  | Indica tema para saúde: saúde do trabalhador (LEDI: temasParaSaude). |  | `oficial` |
| 35 | `st_tema_saude_saude_mental` | `integer` | não |  | Indica tema para saúde: saúde mental (LEDI: temasParaSaude). |  | `oficial` |
| 36 | `st_tema_saude_saude_sex_repro` | `integer` | não |  | Indica tema para saúde: saúde sexual e reprodutiva (LEDI: temasParaSaude). |  | `oficial` |
| 37 | `st_tema_saude_seman_saud_esco` | `integer` | não |  | Indica tema para saúde: semana saúde na escola (LEDI: temasParaSaude). |  | `oficial` |
| 38 | `st_tema_saude_amamentacao` | `integer` | não |  | Indica tema para saúde: amamentação (LEDI: temasParaSaude). |  | `oficial` |
| 39 | `st_tema_saude_intro_alimentar` | `integer` | não |  | Indica tema para saúde: introdução alimentar (LEDI: temasParaSaude). |  | `oficial` |
| 40 | `st_tema_saude_outros` | `integer` | não |  | Indica tema para saúde: outros (LEDI: temasParaSaude). |  | `oficial` |
| 41 | `st_tema_reuniao_vig_em_saude` | `integer` | não |  | Indica tema de reunião: vigilância em saúde (LEDI: temasParaReuniao). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
