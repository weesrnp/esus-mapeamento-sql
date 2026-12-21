# tb_fat_atend_odonto_problemas

Tipo: tabela  
Grupo: fatos  
Colunas: 30  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atend_odonto_problemas só é preenchida quando são processados registros de problemas e/ou condições feitos em um atendimento odontológico e o atendimento em questão é processado.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atnd_odonto_probl` | `bigint` | sim | PK | Código de identificação sequencial dos problemas ou condições registrados. |  | `oficial` |
| 2 | `co_fat_atd_odnt` | `bigint` | não |  | Código de identificação sequencial do atendimento odontológico. Campo co_seq_fat_atd_odnt da tb_fat_atendimento_odonto. |  | `oficial` |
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
| 16 | `nu_cns` | `character(15)` | não |  | CNS do cidadão. Na documentação Bridge 8.7.5 de tb_fat_atend_odonto_problemas aparece grafado como nu_cns_cidadao. |  | `inferida` |
| 17 | `co_dim_cid` | `bigint` | não | FK → tb_dim_cid | Código da CID do problema ou condição. Campo co_seq_dim_cid da tb_dim_cid. |  | `oficial` |
| 18 | `co_dim_ciap` | `bigint` | não | FK → tb_dim_ciap | Código da CIAP do problema ou condição. Campo co_seq_dim_ciap da tb_dim_ciap. |  | `oficial` |
| 19 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 20 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 21 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 22 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 23 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 24 | `nu_uuid_problema` | `character varying(44)` | não |  | Código identificador único do problema ou condição (LEDI: uuidProblema). |  | `oficial` |
| 25 | `co_unico_evolucao` | `character varying(44)` | não |  | Código identificador único da evolução do problema ou condição (LEDI: uuidEvolucaoProblema). |  | `oficial` |
| 26 | `co_sequencial_evolucao` | `bigint` | não |  | Código sequencial da evolução dentro do próprio problema e condição atual (LEDI: coSequencialEvolucao). |  | `oficial` |
| 27 | `co_dim_situacao_problema` | `bigint` | não | FK → tb_dim_situacao_problema | Referência à dimensão de situação do problema ou condição (tb_dim_situacao_problema.co_seq_dim_situacao). |  | `inferida` |
| 28 | `co_dim_data_inicio_problema` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 29 | `co_dim_data_fim_problema` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 30 | `st_avaliado` | `numeric(1,0)` | não |  | Indica se o problema ou condição foi avaliado durante o atendimento (LEDI: isAvaliado). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
