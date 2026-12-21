# tb_fat_ivcf

Tipo: tabela  
Grupo: fatos  
Colunas: 28  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_ivcf é populada sempre que registros de IVCF-20 são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_ivcf` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 3 | `co_dim_municipio` | `bigint` | sim | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 4 | `co_dim_unidade_saude` | `bigint` | sim | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 5 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 6 | `co_dim_cbo` | `bigint` | sim | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 7 | `co_dim_profissional` | `bigint` | sim | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 8 | `co_dim_tempo` | `bigint` | sim | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 9 | `nu_uuid_ficha` | `character varying(92)` | sim |  | Identificador universalmente único do registro. |  | `oficial` |
| 10 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 11 | `nu_cns_cidadao` | `character varying(15)` | não |  | CNS do cidadão. |  | `oficial` |
| 12 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão. |  | `oficial` |
| 13 | `nu_resultado` | `integer` | sim |  | Resultado do registro em pontos (LEDI: resultado). |  | `oficial` |
| 14 | `co_grau_vulnerabilidade` | `bigint` | não | FK → tb_dim_grau_vulnerabilidade | Correspondência do resultado em pontos em graus (Baixo, Médio ou Alto) |  | `oficial` |
| 15 | `st_sg_idade` | `integer` | sim |  | Dimensão "Idade" alterada (LEDI: hasSgIdade). |  | `oficial` |
| 16 | `st_sg_percepcao_saude` | `integer` | sim |  | Dimensão "Percepção da saúde" alterada (LEDI: hasSgPercepcaoSaude). |  | `oficial` |
| 17 | `st_sg_avd_instrumental` | `integer` | sim |  | Dimensão "AVD Instrumental" alterada (LEDI: hasSgAvdInstrumental). |  | `oficial` |
| 18 | `st_sg_avd_basica` | `integer` | sim |  | Dimensão "AVD Básica" alterada (LEDI: hasSgAvdBasica). |  | `oficial` |
| 19 | `st_sg_cognicao` | `integer` | sim |  | Dimensão "Cognição" alterada (LEDI: hasSgCognicao). |  | `oficial` |
| 20 | `st_sg_humor` | `integer` | sim |  | Dimensão "Humor" alterada (LEDI: hasSgHumor). |  | `oficial` |
| 21 | `st_sg_alcance_preensao_pinca` | `integer` | sim |  | Dimensão "Alcance, preensão e pinça", do grupo "Mobilidade", alterada (LEDI: hasSgAlcancePreensaoPinca). |  | `oficial` |
| 22 | `st_sg_cap_aerobica_muscular` | `integer` | sim |  | Dimensão "Capacidade aeróbica e/ou muscular", do grupo "Mobilidade", alterada (LEDI: hasSgCapAerobicaMuscular). |  | `oficial` |
| 23 | `st_sg_marcha` | `integer` | sim |  | Dimensão "Marcha", do grupo "Mobilidade", alterada (LEDI: hasSgMarcha). |  | `oficial` |
| 24 | `st_sg_continencia` | `integer` | sim |  | Dimensão "Continência esfincteriana", do grupo "Mobilidade", alterada (LEDI: hasSgContinencia). |  | `oficial` |
| 25 | `st_sg_visao` | `integer` | sim |  | Dimensão "Visão", do grupo "Comunicação", alterada (LEDI: hasSgVisao). |  | `oficial` |
| 26 | `st_sg_audicao` | `integer` | sim |  | Dimensão "Audição", do grupo "Comunicação", alterada (LEDI: hasSgAudicao). |  | `oficial` |
| 27 | `st_sg_comorbidade` | `integer` | sim |  | Dimensão "Comorbidade múltipla" alterada (LEDI: hasSgComorbidade). |  | `oficial` |
| 28 | `dt_resultado` | `timestamp without time zone` | sim |  | Data e horário do resultado do IVCF-20 (LEDI: dataResultado). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
