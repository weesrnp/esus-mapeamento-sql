# tb_fat_consolidado_cidadao_fad

Tipo: tabela  
Grupo: fatos  
Colunas: 4  
Fonte: `inferida` (`inferida`)

> Consolida por cidadão as datas da última ficha e da última avaliação multidimensional no atendimento domiciliar (FAD).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_conslddo_ciddo_fad` | `bigint` | sim | PK | Chave primária sequencial do registro consolidado de atendimento domiciliar por cidadão. |  | `inferida` |
| 2 | `co_fat_cidadao_pec` | `bigint` | sim |  | Chave do cidadão no DW (tb_fat_cidadao_pec.co_seq_fat_cidadao_pec). |  | `inferida` |
| 3 | `co_dim_tempo_ultima_ficha` | `bigint` | não |  | Data da última ficha de atendimento domiciliar do cidadão (formato YYYYMMDD). |  | `inferida` |
| 4 | `co_dim_tempo_ult_aval_multi` | `bigint` | não |  | Data da última avaliação multidimensional registrada no atendimento domiciliar (formato YYYYMMDD). |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
