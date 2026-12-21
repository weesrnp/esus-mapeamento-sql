# tb_fat_app_atendimento

Tipo: tabela  
Grupo: fatos  
Colunas: 16  
Fonte: `inferida` (`inferida`)

> Registra atendimentos SOAP originados de aplicativos móveis do e-SUS APS, com textos subjetivo, objetivo, avaliação e plano.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_app_atendimento` | `bigint` | sim | PK | Chave primária sequencial do registro de atendimento via aplicativo. |  | `inferida` |
| 2 | `co_dim_tipo_ficha` | `bigint` | sim | FK → tb_dim_tipo_ficha | Chave estrangeira para tb_dim_tipo_ficha.co_seq_dim_tipo_ficha. |  | `inferida` |
| 3 | `co_dim_municipio` | `bigint` | sim | FK → tb_dim_municipio | Chave estrangeira para tb_dim_municipio.co_seq_dim_municipio. |  | `inferida` |
| 4 | `co_dim_unidade_saude` | `bigint` | sim | FK → tb_dim_unidade_saude | Chave estrangeira para tb_dim_unidade_saude.co_seq_dim_unidade_saude. |  | `inferida` |
| 5 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Chave estrangeira para tb_dim_equipe.co_seq_dim_equipe. |  | `inferida` |
| 6 | `co_dim_cbo` | `bigint` | sim | FK → tb_dim_cbo | Chave estrangeira para tb_dim_cbo.co_seq_dim_cbo. |  | `inferida` |
| 7 | `co_dim_profissional` | `bigint` | sim | FK → tb_dim_profissional | Chave estrangeira para tb_dim_profissional.co_seq_dim_profissional. |  | `inferida` |
| 8 | `co_dim_tempo` | `bigint` | sim | FK → tb_dim_tempo | Data de referência no formato inteiro YYYYMMDD (tb_dim_tempo.co_seq_dim_tempo). |  | `inferida` |
| 9 | `nu_uuid_ficha` | `character varying(92)` | sim |  | Identificador único (UUID) da ficha do atendimento. |  | `inferida` |
| 10 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Chave do cidadão no DW (tb_fat_cidadao_pec.co_seq_fat_cidadao_pec). |  | `inferida` |
| 11 | `nu_cns_cidadao` | `character varying(15)` | não |  | CNS do cidadão atendido. |  | `inferida` |
| 12 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão atendido. |  | `inferida` |
| 13 | `ds_subjetivo` | `text` | não |  | Texto livre do componente Subjetivo (S) do registro SOAP. |  | `inferida` |
| 14 | `ds_objetivo` | `text` | não |  | Texto livre do componente Objetivo (O) do registro SOAP. |  | `inferida` |
| 15 | `ds_avaliacao` | `text` | não |  | Texto livre do componente Avaliação (A) do registro SOAP. |  | `inferida` |
| 16 | `ds_plano` | `text` | não |  | Texto livre do componente Plano (P) do registro SOAP. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
