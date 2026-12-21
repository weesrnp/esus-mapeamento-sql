# tb_fat_familia

Tipo: tabela  
Grupo: fatos  
Colunas: 20  
Fonte: `inferida` (`inferida`)

> Consolida a situação vigente da família no território a partir do cadastro domiciliar, incluindo vínculo do responsável e indicadores de residência.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_familia` | `bigint` | sim | PK | Chave primária sequencial do registro consolidado da família. |  | `inferida` |
| 2 | `co_fat_cad_domiciliar` | `bigint` | não |  | Referência ao cadastro domiciliar (tb_fat_cad_domiciliar.co_seq_fat_cad_domiciliar). |  | `inferida` |
| 3 | `co_fat_cad_dom_familia` | `bigint` | não |  | Referência ao vínculo da família no domicílio (tb_fat_cad_dom_familia.co_seq_fat_cad_dom_familia). |  | `inferida` |
| 4 | `co_fat_cidadao` | `bigint` | não |  | Referência ao registro consolidado do responsável familiar em tb_fat_cidadao. |  | `inferida` |
| 5 | `nu_uuid_ficha_cd` | `character varying(92)` | não |  | Identificador único (UUID) da ficha de cadastro domiciliar. |  | `inferida` |
| 6 | `nu_uuid_ficha_cd_origem` | `character varying(92)` | não |  | UUID da ficha de cadastro domiciliar de origem. |  | `inferida` |
| 7 | `nu_cns_responsavel` | `character(15)` | não |  | CNS do responsável familiar. |  | `inferida` |
| 8 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Chave estrangeira para tb_dim_municipio.co_seq_dim_municipio. |  | `inferida` |
| 9 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Chave estrangeira para tb_dim_unidade_saude.co_seq_dim_unidade_saude. |  | `inferida` |
| 10 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Chave estrangeira para tb_dim_equipe.co_seq_dim_equipe. |  | `inferida` |
| 11 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Data de referência no formato inteiro YYYYMMDD (tb_dim_tempo.co_seq_dim_tempo). |  | `inferida` |
| 12 | `co_dim_tempo_validade` | `bigint` | não | FK → tb_dim_tempo | Data de validade do registro familiar (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 13 | `st_registro_valido` | `integer` | não |  | Indica se o registro consolidado da família está válido após o processamento do ETL. |  | `inferida` |
| 14 | `st_responsavel_declarado_ci` | `integer` | não |  | Indica se o responsável foi declarado em ficha de cadastro individual. |  | `inferida` |
| 15 | `st_responsavel_vivo` | `integer` | não |  | Indica se o responsável familiar está registrado como vivo. |  | `inferida` |
| 16 | `st_responsavel_unico` | `integer` | não |  | Indica se há um único responsável familiar identificado. |  | `inferida` |
| 17 | `st_responsavel_ainda_reside` | `integer` | não |  | Indica se o responsável familiar ainda reside no domicílio. |  | `inferida` |
| 18 | `st_familia_ainda_reside` | `integer` | não |  | Indica se a família ainda reside no domicílio. |  | `inferida` |
| 19 | `st_com_domicilio` | `integer` | não |  | Indica se a família possui domicílio vinculado. |  | `inferida` |
| 20 | `nu_cpf_responsavel` | `character varying(11)` | não |  | CPF do responsável familiar. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
