# tb_fat_op_acompanhamento_idosa

Tipo: tabela  
Grupo: fatos  
Colunas: 4  
Fonte: `inferida` (`inferida`)

> Tabela operacional de acompanhamento da pessoa idosa por cidadão, apontando a data da última avaliação multidimensional e o último registro de IVCF.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_op_acomp_idosa` | `bigint` | sim | PK | Chave primária sequencial do acompanhamento operacional da pessoa idosa. |  | `inferida` |
| 2 | `co_fat_cidadao_pec` | `bigint` | sim | FK → tb_fat_cidadao_pec | Chave do cidadão no DW (tb_fat_cidadao_pec.co_seq_fat_cidadao_pec). |  | `inferida` |
| 3 | `dt_ult_avaliacao_mltdimensionl` | `date` | não |  | Data da última avaliação multidimensional (IVCF-20) da pessoa idosa. |  | `inferida` |
| 4 | `ultimo_co_fat_ivcf` | `bigint` | não |  | Referência ao registro mais recente da tabela tb_fat_ivcf para o cidadão. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
