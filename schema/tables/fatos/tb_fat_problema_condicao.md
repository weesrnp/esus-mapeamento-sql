# tb_fat_problema_condicao

Tipo: tabela  
Grupo: fatos  
Colunas: 37  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_problema_condicao é populada sempre que registros de problemas e condições são processados, independente da estratégia de negócio que os originou. Ela reúne, em uma única estrutura, os registros mantidos nas tabelas fato de cada origem, preservando o grão e a natureza dos dados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_problema_condicao` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Referência a tb_fat_cidadao_pec.co_seq_fat_cidadao_pec. Pode ficar nula até o ETL resolver a referência; use nu_cpf_cidadao ou nu_cns como fallback para não perder linhas. |  | `campo` |
| 3 | `co_fat_atendimento` | `bigint` | não |  | Código do atendimento na tabela de origem, interpretado conforme o co_tipo_fonte. |  | `oficial` |
| 4 | `co_tipo_fonte` | `integer` | sim |  | Origem do registro de problema/condição; determina qual tabela de origem corresponde a co_fat_atendimento. | 1 = Atendimento Individual; 2 = Atendimento Odontológico; 3 = Atendimento Domiciliar | `oficial` |
| 5 | `nu_uuid_problema` | `character varying(44)` | não |  | Código identificador único do problema ou condição. Identifica a mesma condição ao longo das suas evoluções (LEDI: uuidProblema). |  | `oficial` |
| 6 | `co_unico_evolucao` | `character varying(44)` | não |  | Código identificador único da evolução do problema ou condição (LEDI: uuidEvolucaoProblema). |  | `oficial` |
| 7 | `co_sequencial_evolucao` | `bigint` | não |  | Código sequencial da evolução dentro do próprio problema ou condição. O maior valor dentro de um mesmo nu_uuid_problema corresponde à última evolução (LEDI: coSequencialEvolucao). |  | `oficial` |
| 8 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do modelo de informação de origem do registro (LEDI: uuidFicha). |  | `oficial` |
| 9 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados (LEDI: uuidDadoSerializado). |  | `oficial` |
| 10 | `nu_atendimento` | `integer` | não |  | Número do atendimento no modelo de informação de origem. Um modelo de informação pode conter mais de um atendimento. |  | `oficial` |
| 11 | `st_avaliado` | `numeric(1,0)` | não |  | Indica se o problema ou condição foi avaliado durante o atendimento. | 0 = Não; 1 = Sim | `oficial` |
| 12 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Data da evolução do problema ou condição. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 13 | `co_dim_data_inicio_problema` | `bigint` | não | FK → tb_dim_tempo | Data de início do problema ou condição. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 14 | `co_dim_data_fim_problema` | `bigint` | não | FK → tb_dim_tempo | Data de fim do problema ou condição. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 15 | `co_dim_ciap` | `bigint` | não | FK → tb_dim_ciap | Código de identificação do CIAP do problema ou condição. Campo co_seq_dim_ciap da tb_dim_ciap. |  | `oficial` |
| 16 | `co_dim_cid` | `bigint` | não | FK → tb_dim_cid | Código de identificação do CID10 do problema ou condição. Campo co_seq_dim_cid da tb_dim_cid. |  | `oficial` |
| 17 | `co_dim_situacao_problema` | `bigint` | não | FK → tb_dim_situacao_problema | Código de identificação da situação do problema ou condição na evolução. Campo co_seq_dim_situacao da tb_dim_situacao_problema. |  | `oficial` |
| 18 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código de identificação do tipo de origem do dado de transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 19 | `co_dim_cbo_1` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO do profissional principal. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 20 | `co_dim_cbo_2` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO do segundo profissional. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 21 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código de identificação do tipo de origem do registro. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 22 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional principal. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 23 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do segundo profissional. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 24 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 25 | `co_dim_profissional_1` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional principal. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 26 | `co_dim_profissional_2` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do segundo profissional. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 27 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 28 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código de identificação do turno do atendimento. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 29 | `co_dim_unidade_saude_1` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional principal. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 30 | `co_dim_unidade_saude_2` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do segundo profissional. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 31 | `nu_ciap` | `character varying(10)` | não |  | Código CIAP do problema ou condição, desnormalizado do campo nu_ciap da tb_dim_ciap. Nulo quando o problema não possui CIAP. |  | `oficial` |
| 32 | `nu_cid` | `character varying(10)` | não |  | Código CID10 do problema ou condição, desnormalizado do campo nu_cid da tb_dim_cid. Nulo quando o problema não possui CID. |  | `oficial` |
| 33 | `nu_identificador_situacao` | `character varying(20)` | não |  | Identificador numérico desnormalizado da situação do problema/condição. | 0 = ativo; 1 = latente | `campo` |
| 34 | `nu_identificador_origem` | `character varying(20)` | não |  | Identificador do tipo de origem do dado de transporte, por exemplo "CRIADO_LOCAL". Desnormalizado da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 35 | `nu_cbo` | `character varying(10)` | não |  | Código CBO do profissional principal, desnormalizado do campo nu_cbo da tb_dim_cbo. |  | `oficial` |
| 36 | `nu_cns` | `character varying(15)` | não |  | CNS do cidadão como veio no modelo de informação (LEDI: cnsCidadao). |  | `oficial` |
| 37 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão como veio no modelo de informação (LEDI: cpfCidadao). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
