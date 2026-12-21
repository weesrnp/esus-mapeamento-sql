# tb_fat_atend_dom_prob_cond

Tipo: tabela  
Grupo: fatos  
Colunas: 28  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atend_dom_prob_cond registra os problemas e condições avaliadas de CIAP2 e CID10 de cada atendimento domiciliar. Cada linha representa um par CIAP2/CID10 registrado no atendimento. Esta tabela foi denominada tb_fat_atend_dom_condicao_aval até a versão 5.3.15, quando foi renomeada e expandida para suportar o controle de evolução de problemas.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atend_dom_prob_cond` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema (denominado co_seq_fat_atnd_dom_condo_aval até a v5.3.15) |  | `oficial` |
| 2 | `co_fat_atend_domiciliar` | `bigint` | não |  | Campo co_seq_fat_atend_domiciliar da tb_fat_atendimento_domiciliar. |  | `oficial` |
| 3 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 4 | `nu_atendimento` | `integer` | não |  | Número sequencial do atendimento no modelo de informação. |  | `oficial` |
| 5 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 6 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 7 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 8 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 9 | `co_dim_profissional_1` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 10 | `co_dim_cbo_1` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 11 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 12 | `co_dim_unidade_saude_1` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 13 | `co_dim_profissional_2` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional auxiliar. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 14 | `co_dim_cbo_2` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional auxiliar. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 15 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional auxiliar. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 16 | `co_dim_unidade_saude_2` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional auxiliar. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 17 | `co_dim_cid` | `bigint` | não | FK → tb_dim_cid | Código do CID10 avaliado. Campo co_seq_dim_cid10 da tb_dim_cid10. |  | `oficial` |
| 18 | `co_dim_ciap` | `bigint` | não | FK → tb_dim_ciap | Código do CIAP2 avaliado. Campo co_seq_dim_ciap da tb_dim_ciap. |  | `oficial` |
| 19 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. |  | `oficial` |
| 20 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 21 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 22 | `nu_uuid_problema` | `character varying(44)` | não |  | Identificador universalmente único do problema/condição na lista de problemas do cidadão. |  | `oficial` |
| 23 | `co_unico_evolucao` | `character varying(44)` | não |  | Código único que identifica a evolução do problema. |  | `oficial` |
| 24 | `co_sequencial_evolucao` | `bigint` | não |  | Número sequencial da evolução do problema. |  | `oficial` |
| 25 | `co_dim_situacao_problema` | `bigint` | não | FK → tb_dim_situacao_problema | Código da situação do problema. Campo co_seq_dim_situacao_problema da tb_dim_situacao_problema. |  | `oficial` |
| 26 | `co_dim_data_inicio_problema` | `bigint` | não | FK → tb_dim_tempo | Data de início do problema de forma estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 27 | `co_dim_data_fim_problema` | `bigint` | não | FK → tb_dim_tempo | Data de fim/resolução do problema de forma estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 28 | `st_avaliado` | `numeric(1,0)` | não |  | Indica se o problema foi avaliado neste atendimento. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
