# tb_fat_cuidado_compartilhado

Tipo: tabela  
Grupo: fatos  
Colunas: 41  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_cuidado_compartilhado é populada sempre que os dados de um cuidado compartilhado são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_cuidado_compartilhd` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 3 | `nu_uuid_evolucao` | `character varying(44)` | não |  | Identificador universalmente único do registro de evolução (LEDI: uuidEvolucao). |  | `oficial` |
| 4 | `co_dim_profissional_evolucao` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional que registrou a evolução. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 5 | `co_dim_cbo_evolucao` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional que registrou a evolução. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 6 | `co_dim_equipe_evolucao` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional que registrou a evolução. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 7 | `co_dim_unidade_saude_evolucao` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional que registrou a evolução. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 8 | `co_dim_municipio_evolucao` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município do profissional que registrou a evolução. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 9 | `dt_evolucao` | `timestamp without time zone` | não |  | Data da evolução do cuidado compartilhado (LEDI: dataEvolucao). |  | `oficial` |
| 10 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno em que foi registrada a evolução. Campo co_seq_dim_faixa_turno da tb_dim_turno. |  | `oficial` |
| 11 | `dt_evolucao_anterior` | `timestamp without time zone` | não |  | Data da evolução anterior a essa do cuidado compartilhado (LEDI: dataEvolucaoAnterior). |  | `oficial` |
| 12 | `co_sequencial_evolucao` | `integer` | não |  | Código sequencial que ordena as evoluções de um Cuidado Compartilhado (LEDI: coSequencialEvolucao). |  | `oficial` |
| 13 | `co_dim_conduta_evolucao` | `bigint` | não | FK → tb_dim_conduta_cuidado | Código da conduta registrada na evolução. Campo co_dim_conduta_evolucao da tb_dim_conduta_cuidado. |  | `oficial` |
| 14 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 15 | `nu_cns_cidadao` | `character varying(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 16 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 17 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 18 | `co_dim_sexo_cidadao` | `bigint` | não | FK → tb_dim_sexo | Código do sexo. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 19 | `dt_nascimento_cidadao` | `date` | não |  | Data de nascimento do cidadão (LEDI: dataNascimentoCidadao). |  | `oficial` |
| 20 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 21 | `nu_uuid_cuidado_compartilhado` | `character varying(44)` | não |  | Identificador universalmente único do registro de Cuidado Compartilhado (LEDI: uuidCuidadoCompartilhado). |  | `oficial` |
| 22 | `co_dim_profissional_solicitant` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional solicitante. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 23 | `co_dim_cbo_solicitante` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional solicitante. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 24 | `co_dim_equipe_solicitante` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional solicitante. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 25 | `co_dim_unidade_saude_solicitnt` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional solicitante. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 26 | `co_dim_municipio_solicitante` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município do profissional solicitante. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 27 | `co_dim_profissional_executante` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional executante. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 28 | `co_dim_cbo_executante` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional executante. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 29 | `co_dim_equipe_executante` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional executante. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 30 | `co_dim_unidade_saude_executant` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional executante. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 31 | `co_dim_municipio_executante` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município do profissional executante. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 32 | `dt_criacao_cuidado` | `timestamp without time zone` | não |  | Data em que foi criado o Cuidado Compartilhado (LEDI: dataCriacaoCuidado). |  | `oficial` |
| 33 | `co_dim_cid` | `bigint` | não | FK → tb_dim_cid | Código do CID10 utilizado no cuidado compartilhado. Campo co_seq_dim_cid10 da tb_dim_cid10. |  | `oficial` |
| 34 | `co_dim_ciap` | `bigint` | não | FK → tb_dim_ciap | Código do CIAP2 utilizado no cuidado compartilhado. Campo co_seq_dim_ciap2 da tb_dim_ciap2. |  | `oficial` |
| 35 | `nu_uuid_ficha_origem` | `character varying(44)` | não |  | Identificador universalmente único do registro do modelo de informação que originou o Cuidado Compartilhado (LEDI: uuidFichaOrigem). |  | `oficial` |
| 36 | `tp_dado_transp_ficha_origem` | `bigint` | não |  | Tipo do modelo de informação que originou o Cuidado Compartilhado (LEDI: tpDadoTranspFichaOrigem). |  | `oficial` |
| 37 | `co_dim_prioridade_cuidado` | `integer` | não | FK → tb_dim_prioridade_cuidado | Código da classificação de prioridade do cuidado compartilhado. Campo co_seq_dim_prioridade_cuidado da tb_dim_prioridade_cuidado. |  | `oficial` |
| 38 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 39 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha. |  | `oficial` |
| 40 | `st_executante` | `integer` | não |  | Status que indica se o profissional que registrou a evolução é o executante. |  | `oficial` |
| 41 | `co_dim_prioridade_cc_reclssfcc` | `integer` | não | FK → tb_dim_prioridade_cuidado | Código da reclassificação de prioridade do cuidado compartilhado. Campo co_seq_dim_prioridade_cuidado da tb_dim_prioridade_cuidado. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
