# tb_fat_cidadao

Tipo: tabela  
Grupo: fatos  
Colunas: 38  
Fonte: `inferida` (`inferida`)

> Consolida o vínculo territorial vigente do cidadão no DW a partir das fichas de cadastro individual e família, mantendo encadeamento histórico por equipe, unidade e município.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_cidadao` | `bigint` | sim | PK | Chave primária sequencial do registro consolidado do cidadão. |  | `inferida` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador único (UUID) da ficha de origem do registro. |  | `inferida` |
| 3 | `nu_uuid_ficha_origem` | `character varying(96)` | não |  | UUID da ficha de cadastro individual de origem inicial do encadeamento. |  | `inferida` |
| 4 | `nu_cns` | `character(15)` | não |  | CNS do cidadão. |  | `inferida` |
| 5 | `co_fat_cad_individual` | `bigint` | não |  | Referência ao registro de cadastro individual (tb_fat_cad_individual.co_seq_fat_cad_individual). |  | `inferida` |
| 6 | `co_fat_familia` | `bigint` | não |  | Referência ao registro consolidado da família (tb_fat_familia.co_seq_fat_familia). |  | `inferida` |
| 7 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Data de referência no formato inteiro YYYYMMDD (tb_dim_tempo.co_seq_dim_tempo). |  | `inferida` |
| 8 | `co_fat_cidadao_raiz` | `bigint` | não |  | Identificador do registro raiz na cadeia de atualizações do cidadão. |  | `inferida` |
| 9 | `co_fat_cidadao_pai1` | `bigint` | não |  | Identificador do registro pai imediato anterior na cadeia do cidadão. |  | `inferida` |
| 10 | `co_fat_cidadao_pai2` | `bigint` | não |  | Identificador do segundo registro ancestral na cadeia do cidadão. |  | `inferida` |
| 11 | `co_dim_tempo_validade` | `bigint` | não | FK → tb_dim_tempo | Data de validade do registro no escopo geral (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 12 | `co_dim_linha_tempo_validade` | `bigint` | não | FK → tb_dim_tempo | Data de validade na linha do tempo geral do cidadão (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 13 | `co_fat_cidadao_raiz_equipe` | `bigint` | não |  | Identificador do registro raiz na cadeia de atualizações dentro da equipe. |  | `inferida` |
| 14 | `co_fat_cidadao_pai1_equipe` | `bigint` | não |  | Identificador do registro pai imediato dentro da equipe. |  | `inferida` |
| 15 | `co_fat_cidadao_pai2_equipe` | `bigint` | não |  | Identificador do segundo registro ancestral dentro da equipe. |  | `inferida` |
| 16 | `co_dim_tempo_valdd_equipe` | `bigint` | não | FK → tb_dim_tempo | Data de validade do registro no escopo da equipe (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 17 | `co_dim_linha_tempo_valdd_equp` | `bigint` | não | FK → tb_dim_tempo | Data de validade na linha do tempo da equipe (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 18 | `co_fat_cidadao_raiz_undde_sade` | `bigint` | não |  | Identificador do registro raiz na cadeia de atualizações dentro da unidade de saúde. |  | `inferida` |
| 19 | `co_fat_cidadao_pai1_undde_sade` | `bigint` | não |  | Identificador do registro pai imediato dentro da unidade de saúde. |  | `inferida` |
| 20 | `co_fat_cidadao_pai2_undde_sade` | `bigint` | não |  | Identificador do segundo registro ancestral dentro da unidade de saúde. |  | `inferida` |
| 21 | `co_dim_tempo_valdd_unidd_saud` | `bigint` | não | FK → tb_dim_tempo | Data de validade do registro no escopo da unidade de saúde (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 22 | `co_dim_lnh_vldd_unidd_sad` | `bigint` | não | FK → tb_dim_tempo | Data de validade na linha do tempo da unidade de saúde (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 23 | `co_fat_cidadao_raiz_municipio` | `bigint` | não |  | Identificador do registro raiz na cadeia de atualizações dentro do município. |  | `inferida` |
| 24 | `co_fat_cidadao_pai1_municipio` | `bigint` | não |  | Identificador do registro pai imediato dentro do município. |  | `inferida` |
| 25 | `co_fat_cidadao_pai2_municipio` | `bigint` | não |  | Identificador do segundo registro ancestral dentro do município. |  | `inferida` |
| 26 | `co_dim_tempo_valdd_municipio` | `bigint` | não | FK → tb_dim_tempo | Data de validade do registro no escopo do município (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 27 | `co_dim_linha_valdd_municipio` | `bigint` | não | FK → tb_dim_tempo | Data de validade na linha do tempo do município (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 28 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Chave estrangeira para tb_dim_municipio.co_seq_dim_municipio. |  | `inferida` |
| 29 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Chave estrangeira para tb_dim_unidade_saude.co_seq_dim_unidade_saude. |  | `inferida` |
| 30 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Chave estrangeira para tb_dim_equipe.co_seq_dim_equipe. |  | `inferida` |
| 31 | `st_responsavel_familiar` | `integer` | não |  | Indica se o cidadão é responsável familiar no registro. |  | `inferida` |
| 32 | `st_mudou` | `integer` | não |  | Indica se há registro de mudança de território do cidadão. |  | `inferida` |
| 33 | `st_vivo` | `integer` | não |  | Indica se o cidadão está registrado como vivo (sem óbito). |  | `inferida` |
| 34 | `st_ativo_territorio` | `integer` | não |  | Indica se o cidadão está ativo no território. |  | `inferida` |
| 35 | `st_processo_linha_tempo` | `integer` | não |  | Flag de controle indicando se a linha do tempo do cidadão foi processada pelo ETL. |  | `inferida` |
| 36 | `st_processo_familia` | `integer` | não |  | Flag de controle indicando se o vínculo familiar foi processado pelo ETL. |  | `inferida` |
| 37 | `st_ficha_inativa` | `integer` | não |  | Indica se a ficha de cadastro individual de origem está inativa. |  | `inferida` |
| 38 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
