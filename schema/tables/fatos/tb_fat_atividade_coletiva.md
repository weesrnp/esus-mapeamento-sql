# tb_fat_atividade_coletiva

Tipo: tabela  
Grupo: fatos  
Colunas: 27  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atividade_coletiva é populada sempre que os dados de uma Atividade Coletiva são processados. Ela representa o cabeçalho da atividade, com os dados gerais do evento.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atividade_coletiva` | `bigint` | sim | PK | Código de identificação sequencial de atividade coletiva. |  | `oficial` |
| 2 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 3 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 4 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 5 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 6 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 7 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 8 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 9 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno em que a atividade foi realizada. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 10 | `co_dim_undd_sade_acdm_sade` | `bigint` | não | FK → tb_dim_unidade_saude | Código da unidade de saúde ou academia da saúde onde ocorreu a atividade. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 11 | `co_dim_procedimento` | `bigint` | não | FK → tb_dim_procedimento | Código do procedimento SIGTAP vinculado. Campo co_seq_dim_procedimento da tb_dim_procedimento. |  | `oficial` |
| 12 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 13 | `nu_participantes` | `integer` | não |  | Número de cidadãos participantes registrados na seção de participantes (LEDI: numParticipantes). |  | `oficial` |
| 14 | `nu_participantes_registrados` | `integer` | não |  | Número de cidadãos participantes registrados na seção de participantes. |  | `oficial` |
| 15 | `nu_avaliacoes_alteradas` | `integer` | não |  | Número de avaliações alteradas registradas na seção de participantes. |  | `oficial` |
| 16 | `co_dim_tipo_atividade` | `bigint` | não | FK → tb_dim_tipo_atividade | Código do tipo de atividade. Campo co_seq_dim_tipo_atividade da tb_dim_tipo_atividade. |  | `oficial` |
| 17 | `ds_filtro_tema_reuniao` | `character varying(4000)` | não |  | Agrupa todos os identificadores dos temas para reunião informados na atividade coletiva. |  | `oficial` |
| 18 | `ds_filtro_tema_para_saude` | `character varying(4000)` | não |  | Agrupa todos os identificadores dos temas para saúde informados na atividade coletiva. |  | `oficial` |
| 19 | `ds_filtro_public_alvo` | `character varying(4000)` | não |  | Agrupa todos os identificadores dos públicos alvo informados na atividade coletiva. |  | `oficial` |
| 20 | `ds_filtro_pratica_em_saude` | `character varying(4000)` | não |  | Agrupa todos os identificadores das práticas em saúde informadas na atividade coletiva. |  | `oficial` |
| 21 | `st_pse_educacao` | `integer` | não |  | Indica se a atividade foi realizada no âmbito do PSE — Educação (LEDI: pseEducacao). |  | `oficial` |
| 22 | `st_pse_saude` | `integer` | não |  | Indica se a atividade foi realizada no âmbito do PSE — Saúde (LEDI: pseSaude). |  | `oficial` |
| 23 | `ds_outra_localidade` | `character varying(250)` | não |  | Descrição de outra localidade quando o campo "local de atividade" for "Outro". |  | `oficial` |
| 24 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 25 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 26 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 27 | `co_dim_inep` | `bigint` | não | FK → tb_dim_inep | Código INEP da escola onde ocorreu a atividade (PSE). Campo co_seq_dim_inep da tb_dim_inep. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
