# tb_dim_aleitamento

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de tipos de aleitamento materno registrada nos atendimentos individuais.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_aleitamento` | `bigint` | sim | PK | Chave primária sequencial da dimensão de aleitamento materno. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador do tipo de aleitamento materno. |  | `inferida` |
| 3 | `ds_aleitamento` | `character varying(500)` | não |  | Descrição do tipo de aleitamento materno. |  | `inferida` |
| 4 | `co_ordem` | `integer` | não |  | Ordem de exibição do item em listagens e relatórios. |  | `inferida` |

Referenciada por: `tb_fat_atendimento_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
