# tb_dim_procedencia_origem

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de procedências/origens da atenção domiciliar, referenciada em tb_fat_avaliacao_elegibilidade.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_procedencia_origem` | `bigint` | sim | PK | Chave primária sequencial da dimensão de procedência/origem na atenção domiciliar. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador da procedência/origem. |  | `inferida` |
| 3 | `ds_procedencia_origem` | `character varying(500)` | não |  | Descrição da procedência ou origem do paciente na atenção domiciliar. |  | `inferida` |
| 4 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `inferida` |

Referenciada por: `tb_fat_avaliacao_elegibilidade`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
