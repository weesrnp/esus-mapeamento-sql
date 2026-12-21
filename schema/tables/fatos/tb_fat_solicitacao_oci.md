# tb_fat_solicitacao_oci

Tipo: tabela  
Grupo: fatos  
Colunas: 19  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_solicitacao_oci é populada sempre que atendimentos individuais e odontológicos com algum registro de procedimentos do grupo 09 - Procedimento para Oferta de Cuidado Integrado são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_oci` | `bigint` | sim | PK | Identificador sequencial da tabela. |  | `oficial` |
| 2 | `co_dim_tipo_ficha` | `bigint` | sim | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 3 | `nu_uuid_ficha` | `character varying(92)` | sim |  | Identificador do modelo de informação (LEDI: uuidFicha). |  | `oficial` |
| 4 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados (LEDI: uuidDadoSerializado). |  | `oficial` |
| 5 | `co_dim_municipio` | `bigint` | sim | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 6 | `co_dim_unidade_saude_1` | `bigint` | sim | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional principal. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 7 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional principal. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 8 | `co_dim_cbo_1` | `bigint` | sim | FK → tb_dim_cbo | Código de identificação do CBO profissional principal. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 9 | `co_dim_profissional_1` | `bigint` | sim | FK → tb_dim_profissional | Código de identificação do profissional principal. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 10 | `co_dim_unidade_saude_2` | `bigint` | sim | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional secundário. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 11 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional secundário. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 12 | `co_dim_cbo_2` | `bigint` | sim | FK → tb_dim_cbo | Código de identificação do CBO profissional secundário. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 13 | `co_dim_profissional_2` | `bigint` | sim | FK → tb_dim_profissional | Código de identificação do profissional secundário. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 14 | `co_dim_tempo` | `bigint` | sim | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 15 | `co_dim_turno` | `bigint` | sim | FK → tb_dim_turno | Código de identificação do turno. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 16 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Código de identificação do cidadão. Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 17 | `nu_cns_cidadao` | `character varying(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 18 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 19 | `co_dim_procedimento` | `bigint` | sim | FK → tb_dim_procedimento | Código de identificação do procedimento. Campo co_seq_dim_procedimento da tb_dim_procedimento. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
