# tb_fat_vacinacao_vacina

Tipo: tabela  
Grupo: fatos  
Colunas: 31  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_vacinacao_vacina registra cada vacina aplicada em um atendimento de vacinação processado. Cada linha representa uma vacina individual e está vinculada à tb_fat_vacinacao pelo campo co_fat_vacinacao.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_vacinacao_vacina` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_fat_vacinacao` | `bigint` | não |  | Código de identificação da vacinação. Campo co_seq_fat_vacinacao da tb_fat_vacinacao. |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 6 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 7 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 8 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 9 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 10 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 11 | `nu_atendimento` | `integer` | não |  | Número sequencial do atendimento no modelo de informação. Um modelo de informação pode conter mais de um atendimento, esse campo é utilizado para ordenar os atendimentos dentro de um mesmo envio. |  | `oficial` |
| 12 | `co_dim_imunobiologico` | `bigint` | não | FK → tb_dim_imunobiologico | Código do imunobiológico aplicado. Campo co_seq_dim_imunobiologico da tb_dim_imunobiologico. |  | `oficial` |
| 13 | `co_dim_estrategia_vacinacao` | `bigint` | não | FK → tb_dim_estrategia_vacinacao | Código da estratégia de vacinação. Campo co_seq_dim_estrategia_vacinacao da tb_dim_estrategia_vacinacao. |  | `oficial` |
| 14 | `co_dim_dose_imunobiologico` | `bigint` | não | FK → tb_dim_dose_imunobiologico | Código da dose do imunobiológico aplicada. Campo co_seq_dim_dose_imunobiologico da tb_dim_dose_imunobiologico. |  | `oficial` |
| 15 | `no_lote` | `character varying(255)` | não |  | Número do lote da vacina aplicada. |  | `oficial` |
| 16 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. |  | `oficial` |
| 17 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 18 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 19 | `co_dim_grupo_atendimento` | `bigint` | não | FK → tb_dim_grupo_atendimento | Código do grupo de atendimento da vacinação. Campo co_seq_dim_grupo_atendimento da tb_dim_grupo_atendimento. |  | `oficial` |
| 20 | `st_registro_anterior` | `integer` | não |  | Distingue dose aplicada na unidade de transcrição retroativa de caderneta anterior. Ambas contam para cobertura vacinal; apenas 0 conta como produção local. | 0 = aplicada na unidade; 1 = transcrição de caderneta anterior | `campo` |
| 21 | `co_dim_tempo_vacina_aplicada` | `bigint` | não | FK → tb_dim_tempo | Data em que a vacina foi aplicada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 22 | `st_aplicado_exterior` | `integer` | não |  | Indica se a vacina foi aplicada no exterior. |  | `oficial` |
| 23 | `co_dim_cbo_prescritor` | `bigint` | sim | FK → tb_dim_cbo | Código do CBO do profissional que prescreveu a vacina. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 24 | `co_dim_cid_motivo_indicacao` | `bigint` | sim | FK → tb_dim_cid | Código do CID10 que motivou a indicação da vacina. Campo co_seq_dim_cid10 da tb_dim_cid10. |  | `oficial` |
| 25 | `st_pesquisa_clinica` | `integer` | sim |  | Indica se a vacina faz parte de uma pesquisa clínica. |  | `oficial` |
| 26 | `ds_anvisa_protocolo_estudo` | `character varying(255)` | não |  | Indica o número do protocolo do estudo clínico na Anvisa. |  | `oficial` |
| 27 | `ds_anvisa_protocolo_versao` | `character varying(255)` | não |  | Indica o número da versão do protocolo do estudo na Anvisa. |  | `oficial` |
| 28 | `ds_anvisa_numero_registro` | `character varying(255)` | não |  | Indica o número do registro sanitário da vacina na Anvisa. |  | `oficial` |
| 29 | `co_dim_via_adm_vacina` | `bigint` | não | FK → tb_dim_via_adm_vacina | Código da via de administração da vacina. Campo co_seq_dim_via_adm_vacina da tb_dim_via_adm_vacina. |  | `oficial` |
| 30 | `co_dim_local_apl_vacina` | `bigint` | não | FK → tb_dim_local_apl_vacina | Código do local de aplicação da vacina. Campo co_seq_dim_local_apl_vacina da tb_dim_local_apl_vacina. |  | `oficial` |
| 31 | `co_dim_imunobiologico_fabrc` | `bigint` | não | FK → tb_dim_imunobiologico_fabrcnt | Código do fabricante do imunobiológico. Campo co_seq_dim_imunobiologico_fabrc da tb_dim_imunobiologico_fabrc. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
