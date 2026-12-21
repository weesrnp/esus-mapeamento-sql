# tb_fat_atvdd_coletiva_part

Tipo: tabela  
Grupo: fatos  
Colunas: 27  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atvdd_coletiva_part registra os cidadãos participantes de uma atividade coletiva. Cada linha representa um participante individual e armazena dados de identificação, antropometria e avaliação.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atvdd_cltv_part` | `bigint` | sim | PK | Código de identificação sequencial do cidadão participante de um atividade coletiva. |  | `oficial` |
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
| 13 | `nu_participante_cns` | `character(15)` | não |  | CNS do participante (LEDI: cnsParticipante). |  | `oficial` |
| 14 | `dt_participante_nascimento` | `date` | não |  | Data de nascimento do participante (LEDI: dataNascimento). |  | `oficial` |
| 15 | `co_dim_participante_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo do participante. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 16 | `st_avaliacao_alterada` | `integer` | não |  | Indica se a avaliação do participante está alterada (LEDI: avaliacaoAlterada). |  | `oficial` |
| 17 | `st_pcnt_cessou_habito_fumar` | `integer` | não |  | Indica se o participante cessou o hábito de fumar (LEDI: cessouHabitoFumar). |  | `oficial` |
| 18 | `st_pcnt_abandonou_grupo` | `integer` | não |  | Indica se o participante abandonou o grupo (LEDI: abandonouGrupo). |  | `oficial` |
| 19 | `nu_participante_altura` | `double precision` | não |  | Altura do participante em centímetros (LEDI: altura). |  | `oficial` |
| 20 | `nu_participante_peso` | `double precision` | não |  | Peso do participante em quilogramas (LEDI: peso). |  | `oficial` |
| 21 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados (LEDI: uuidDadoSerializado). |  | `oficial` |
| 22 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 23 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 24 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 25 | `nu_cpf_participante` | `character varying(11)` | não |  | CPF do participante (LEDI: cpfParticipante). |  | `oficial` |
| 26 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o participante não possui CPF (LEDI: stCidadaoNaoPossuiCpf). |  | `oficial` |
| 27 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
