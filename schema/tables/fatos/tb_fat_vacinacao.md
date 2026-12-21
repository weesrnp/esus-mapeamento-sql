# tb_fat_vacinacao

Tipo: tabela  
Grupo: fatos  
Colunas: 35  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_vacinacao é populada sempre que os dados de um registro de Vacinação são processados. Ela armazena o cabeçalho do atendimento de vacinação.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_vacinacao` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 3 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 4 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 5 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 6 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 7 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 8 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 9 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária do cidadão. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 10 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 11 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 12 | `nu_atendimento` | `integer` | não |  | Número sequencial do atendimento no modelo de informação. Um modelo de informação pode conter mais de um atendimento, esse campo é utilizado para ordenar os atendimentos dentro um mesmo envio. |  | `oficial` |
| 13 | `nu_prontuario` | `character varying(30)` | não |  | Número do prontuário do cidadão criptografado (LEDI: numProntuario). |  | `oficial` |
| 14 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 15 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dtNascimento). |  | `oficial` |
| 16 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo do cidadão. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 17 | `co_dim_local_atendimento` | `bigint` | não | FK → tb_dim_local_atendimento | Código do local de atendimento. Campo co_seq_dim_local_atendimento da tb_dim_local_atendimento. |  | `oficial` |
| 18 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 19 | `st_viajante` | `integer` | não |  | Indica se o cidadão é viajante. |  | `oficial` |
| 20 | `st_comunicante_hanseniase` | `integer` | não |  | Indica se o cidadão é comunicante de hanseníase (LEDI: comunicanteHanseniase). |  | `oficial` |
| 21 | `ds_filtro_imunobiologico` | `character varying(4000)` | não |  | Campo de filtro com os imunobiológicos aplicados. |  | `oficial` |
| 22 | `ds_filtro_estrategia_vacinacao` | `character varying(4000)` | não |  | Campo de filtro com as estratégias de vacinação utilizadas. |  | `oficial` |
| 23 | `ds_filtro_dose_imunobiologico` | `character varying(4000)` | não |  | Campo de filtro com as doses dos imunobiológicos. |  | `oficial` |
| 24 | `ds_filtro_lote` | `character varying(4000)` | não |  | Campo de filtro com os lotes das vacinas. |  | `oficial` |
| 25 | `ds_filtro_fabricante` | `character varying(4000)` | não |  | Campo de filtro com os fabricantes das vacinas. |  | `oficial` |
| 26 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC e-SUS-APS, terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 27 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 28 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Código de identificação sequencial do cidadão. Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 29 | `dt_inicial_atendimento` | `timestamp with time zone` | não |  | Data e hora de início do atendimento no formato YYYY-MM-DD HH:MM:SS.MMM (LEDI: dataHoraInicialAtendimento). |  | `oficial` |
| 30 | `dt_final_atendimento` | `timestamp with time zone` | não |  | Data e hora de término do atendimento no formato YYYY-MM-DD HH:MM:SS.MMM (LEDI: dataHoraFinalAtendimento). |  | `oficial` |
| 31 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 32 | `ds_filtro_grupo_atendimento` | `character varying(4000)` | não |  | Campo de filtro com os grupos de atendimento. |  | `oficial` |
| 33 | `co_dim_condicao_maternal` | `bigint` | não | FK → tb_dim_condicao_maternal | Código da condição maternal da cidadã. Campo co_seq_dim_condicao_maternal da tb_dim_condicao_maternal. |  | `oficial` |
| 34 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 35 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
