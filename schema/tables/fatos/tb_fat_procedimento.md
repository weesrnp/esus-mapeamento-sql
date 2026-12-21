# tb_fat_procedimento

Tipo: tabela  
Grupo: fatos  
Colunas: 19  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_procedimento é populada sempre que os dados de um procedimento são processados. Os dados processados nessa tabela podem se referir tanto a procedimentos individualizados (quando há referência a um cidadão), quanto a procedimentos consolidados (quando não há referência a um cidadão).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_procedimento` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 3 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 4 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de sáude do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 5 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 6 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 7 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 8 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 9 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 10 | `nr_proc_consdd_pressao_arteria` | `integer` | não |  | Quantidade de aferições de pressão realizadas (LEDI: numTotalAfericaoPa). |  | `oficial` |
| 11 | `nr_proc_consdd_temperatura` | `integer` | não |  | Quantidade de aferições de temperatura realizadas (LEDI: numTotalAfericaoTemperatura). |  | `oficial` |
| 12 | `nr_proc_consdd_curativo_simple` | `integer` | não |  | Quantidade de curativos simples realizados (LEDI: numTotalCurativoSimples). |  | `oficial` |
| 13 | `nr_proc_consdd_mate_exame_labo` | `integer` | não |  | Quantidade de coletas para exame laboratorial realizadas (LEDI: numTotalColetaMaterialParaExameLaboratorial). |  | `oficial` |
| 14 | `nr_proc_consdd_glicemia_capila` | `integer` | não |  | Quantidade de aferições de glicemia capilar realizadas (LEDI: numTotalGlicemiaCapilar). |  | `oficial` |
| 15 | `nr_proc_consdd_medicao_altura` | `integer` | não |  | Quantidade de aferições de altura realizadas (LEDI: numTotalMedicaoAltura). |  | `oficial` |
| 16 | `nr_proc_consdd_medicao_peso` | `integer` | não |  | Quantidade de aferições de peso realizadas (LEDI: numTotalMedicaoPeso). |  | `oficial` |
| 17 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha. |  | `oficial` |
| 18 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 19 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
