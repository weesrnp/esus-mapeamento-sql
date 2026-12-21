# tb_fat_fichas

Tipo: tabela  
Grupo: fatos  
Colunas: 10  
Fonte: `inferida` (`inferida`)

> Índice geral das fichas processadas no DW, relacionando tipo de ficha, origem do dado, UUID de ficha e transporte, unidade, equipe e data.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_fichas` | `bigint` | sim | PK | Chave primária sequencial do índice de fichas processadas. |  | `inferida` |
| 2 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Chave estrangeira para tb_dim_tipo_ficha.co_seq_dim_tipo_ficha. |  | `inferida` |
| 3 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Chave estrangeira para tb_dim_municipio.co_seq_dim_municipio. |  | `inferida` |
| 4 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Chave estrangeira para tb_dim_unidade_saude.co_seq_dim_unidade_saude. |  | `inferida` |
| 5 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Chave estrangeira para tb_dim_equipe.co_seq_dim_equipe. |  | `inferida` |
| 6 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Data de referência no formato inteiro YYYYMMDD (tb_dim_tempo.co_seq_dim_tempo). |  | `inferida` |
| 7 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador único (UUID) da ficha. |  | `inferida` |
| 8 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador único (UUID) do dado na camada de transporte. |  | `inferida` |
| 9 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Referência ao tipo de origem do dado de transporte (tb_dim_tipo_origem_dado_transp.co_seq_dim_tp_orgm_dado_transp). |  | `inferida` |
| 10 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Referência ao tipo de origem CDS da ficha (tb_dim_tipo_origem.co_seq_dim_tipo_origem). |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
