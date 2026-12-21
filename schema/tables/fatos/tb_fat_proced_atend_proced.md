# tb_fat_proced_atend_proced

Tipo: tabela  
Grupo: fatos  
Colunas: 23  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_proced_atend_proced é populada quando os dados de um procedimento são processados. Os dados processados nessa tabela se referem apenas a procedimentos individualizados (quando há referência a um cidadão).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_proced_atend_proced` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_fat_procedimento` | `bigint` | não |  | Campo co_seq_fat_procedimento da tb_fat_procedimentos e tb_fat_proced_atend. |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de sáude do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 6 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 7 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 8 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 9 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 10 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 11 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_faixa_turno da tb_dim_turno. |  | `oficial` |
| 12 | `co_dim_local_atendimento` | `bigint` | não | FK → tb_dim_local_atendimento | Código do local de atendimento. Campo co_seq_dim_local_atendimento da tb_dim_local_atendimento. |  | `oficial` |
| 13 | `st_escuta_inicial` | `integer` | não |  | Status que indica a realização da escuta inicial (LEDI: statusEscutaInicialOrientacao). |  | `oficial` |
| 14 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 15 | `nu_atendimento` | `integer` | não |  | Um modelo de informação pode conter mais de um atendimento esse campo é utilizado para ordenar os atendimentos dentro um mesmo envio. Campo nu_atendimento da tb_fat_proced_atend. |  | `oficial` |
| 16 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 17 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dtNascimento). |  | `oficial` |
| 18 | `co_dim_procedimento` | `bigint` | não | FK → tb_dim_procedimento | Código procedimento do atendimento. Campo co_seq_dim_procedimento da tb_dim_procedimento. |  | `oficial` |
| 19 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha. |  | `oficial` |
| 20 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 21 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 22 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 23 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
