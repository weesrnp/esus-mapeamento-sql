# tb_fat_consolidado_cidadao_fp

Tipo: tabela  
Grupo: fatos  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_consolidado_cidadao_fp é populada quando os dados de um procedimento são processados. Os dados processados nessa tabela se referem apenas a procedimentos individualizados (quando há referência a um cidadão).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_conslddo_ciddo_fp` | `bigint` | sim | PK | Código de identificação sequencial dos fatos consolidados de um cidadão. |  | `oficial` |
| 2 | `co_fat_cidadao_pec` | `bigint` | sim | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 3 | `co_dim_tempo_ultima_ficha` | `bigint` | não |  | Responsável por armazenar as datas de processamento do último modelo de informação de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 6 | `co_dim_tempo_ult_aval_multi` | `bigint` | não |  | Responsável por armazenar a data da última avaliação multiprofissional de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
