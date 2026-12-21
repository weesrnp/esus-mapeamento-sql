# tb_dim_cidadao_pec_grupo

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de referências de cadastro de um mesmo cidadão, agrupando chaves equivalentes no DW.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_cidadao_pec_grupo` | `bigint` | sim | PK | Chave primária sequencial do agrupamento de referências de cidadão. |  | `inferida` |
| 2 | `co_identificacao` | `character varying(96)` | não |  | Valor da chave ou identificador usado para correlacionar registros de um mesmo cidadão. |  | `inferida` |
| 3 | `tp_identificacao` | `integer` | não |  | Tipo do identificador armazenado em co_identificacao (ex.: CPF, CNS ou chave interna). |  | `inferida` |
| 4 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Chave estrangeira para tb_fat_cidadao_pec (registro de cidadão no DW). |  | `inferida` |
| 5 | `co_cidadao` | `bigint` | não |  | Código do cidadão na base transacional (tb_cidadao), sem FK declarada no esquema. |  | `inferida` |
| 6 | `co_cidadao_master` | `bigint` | não |  | Código do cidadão mestre consolidado em casos de unificação/deduplicação. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
