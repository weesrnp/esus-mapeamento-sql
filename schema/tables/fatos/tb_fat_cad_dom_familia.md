# tb_fat_cad_dom_familia

Tipo: tabela  
Grupo: fatos  
Colunas: 28  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_cad_dom_familia é populada para cada família registrada em um Cadastro Domiciliar e Territorial. Cada registro representa um núcleo familiar dentro do domicílio e está vinculado à tb_fat_cad_domiciliar pelo campo co_fat_cad_domiciliar.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_cad_dom_familia` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuid). |  | `oficial` |
| 3 | `nu_uuid_ficha_origem` | `character varying(92)` | não |  | UUID do modelo de informação de origem do domicílio (LEDI: uuidFichaOriginadora). |  | `oficial` |
| 4 | `st_recusa_cadastro` | `integer` | não |  | Indica se houve recusa ao cadastramento (LEDI: statusTermoRecusa). |  | `oficial` |
| 5 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 6 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 7 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 8 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 9 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 10 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 11 | `co_dim_tempo_validade` | `bigint` | não | FK → tb_dim_tempo | Armazena a data de validade do cadastro de forma estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 12 | `co_dim_tempo_validade_recusa` | `bigint` | não | FK → tb_dim_tempo | Armazena a data de validade em caso de recusa de cadastro. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 13 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 14 | `nu_cns_responsavel` | `character(15)` | não |  | CNS do responsável familiar (LEDI: numeroCnsResponsavel). |  | `oficial` |
| 15 | `dt_nascimento` | `date` | não |  | Data de nascimento do responsável familiar (LEDI: dataNascimentoResponsavel). |  | `oficial` |
| 16 | `dt_inicio_residencia` | `date` | não |  | Data de início de residência da família no domicílio (LEDI: resideDesde). |  | `oficial` |
| 17 | `st_mudou` | `integer` | não |  | Indica se a família se mudou do domicílio (LEDI: stMudanca). |  | `oficial` |
| 18 | `co_dim_tipo_renda_familiar` | `bigint` | não | FK → tb_dim_tipo_renda_familiar | Código do tipo de renda familiar. Campo co_seq_dim_tipo_renda_familiar da tb_dim_tipo_renda_familiar. |  | `oficial` |
| 19 | `st_normaliza_ficha_cadastros` | `integer` | não |  | Flag de controle de normalização do modelo de informação de cadastros. |  | `oficial` |
| 20 | `co_fat_cad_domiciliar` | `bigint` | não |  | Campo co_seq_fat_cad_domiciliar da tb_fat_cad_domiciliar ao qual esta família pertence. |  | `oficial` |
| 21 | `nu_micro_area` | `character varying(3)` | não |  | Número da microárea onde a família reside (LEDI: microArea). |  | `oficial` |
| 22 | `qt_membro_familiar` | `integer` | não |  | Quantidade de membros da família (LEDI: numeroMembrosFamilia). |  | `oficial` |
| 23 | `nu_prontuario` | `character varying(65)` | não |  | Número do prontuário do responsável familiar (LEDI: numeroProntuario). |  | `oficial` |
| 24 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados (LEDI: uuidDadoSerializado). |  | `oficial` |
| 25 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 26 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 27 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec referente ao responsável familiar. |  | `oficial` |
| 28 | `nu_cpf_responsavel` | `character varying(11)` | não |  | CPF do responsável familiar (LEDI: cpfResponsavel). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
