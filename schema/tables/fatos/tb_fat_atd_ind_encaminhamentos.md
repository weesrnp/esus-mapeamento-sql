# tb_fat_atd_ind_encaminhamentos

Tipo: tabela  
Grupo: fatos  
Colunas: 27  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atd_ind_encaminhamentos só é preenchida quando são processados registros de encaminhamento para serviço especializado em um atendimento individual e o atendimento em questão é processado.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atd_ind_encaminham` | `bigint` | sim | PK | Código de identificação sequencial dos encaminhamentos registrados. |  | `oficial` |
| 2 | `co_fat_atd_ind` | `bigint` | não | FK → tb_fat_atendimento_individual | Código de identificação sequencial do atendimento individual. Campo co_seq_fat_atd_ind da tb_fat_atendimento_individual. |  | `oficial` |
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
| 14 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados (LEDI: uuidFicha). |  | `oficial` |
| 15 | `nu_atendimento` | `integer` | não |  | Um modelo de informação pode conter mais de um atendimento esse campo é utilizado para ordenar os atendimentos dentro um mesmo envio. |  | `oficial` |
| 16 | `nu_cns_cidadao` | `character varying(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 17 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha. |  | `oficial` |
| 18 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 19 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 20 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 21 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 22 | `co_dim_especialidade` | `bigint` | não | FK → tb_dim_especialidade | Código da especialidade do profissional de saúde para qual o cidadão foi encaminhado. Campo co_seq_dim_especialidade da tb_dim_especialidade. |  | `oficial` |
| 23 | `co_dim_cid10` | `bigint` | não | FK → tb_dim_cid | Código do CID10 utilizado no encaminhamento. Campo co_seq_dim_cid10 da tb_dim_cid10. |  | `oficial` |
| 24 | `co_dim_classificacao_risc_enc` | `bigint` | não | FK → tb_dim_classificacao_risc_enc | Código da classificação de risco do encaminhamento. Campo co_seq_dim_classific_risc_enc da tb_dim_classificacao_risc_enc. |  | `oficial` |
| 25 | `co_dim_ciap2` | `bigint` | não | FK → tb_dim_ciap | Código do CIAP2 utilizado no encaminhamento. Campo co_seq_dim_ciap2 da tb_dim_ciap2. |  | `oficial` |
| 26 | `co_dim_cbo_guia_encaminhamento` | `bigint` | não | FK → tb_dim_cbo | Código do CBO do profissional que assina o guia de encaminhamento. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 27 | `co_dim_classificacao_prioridad` | `bigint` | não | FK → tb_dim_prioridade_cuidado | Código da classificação de prioridade do encaminhamento. Campo co_seq_dim_prioridade_cuidado da tb_dim_prioridade_cuidado. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
