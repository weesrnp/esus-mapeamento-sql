# tb_dim_conduta_ad

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de condutas do Atendimento Domiciliar (AD), referenciada em tb_fat_atendimento_domiciliar.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_conduta_ad` | `bigint` | sim | PK | Chave primária sequencial da dimensão de conduta de atenção domiciliar. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador da conduta de atenção domiciliar. |  | `inferida` |
| 3 | `ds_conduta_ad` | `character varying(500)` | não |  | Descrição da conduta tomada no atendimento domiciliar. |  | `inferida` |

Referenciada por: `tb_fat_atendimento_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
