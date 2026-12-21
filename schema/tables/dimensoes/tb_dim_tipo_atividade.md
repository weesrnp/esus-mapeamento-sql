# tb_dim_tipo_atividade

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os tipos de atividade coletiva (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_atividade` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador do tipo de atividade. |  | `oficial` |
| 3 | `ds_tipo_atividade` | `character varying(500)` | não |  | Descrição do tipo de atividade. |  | `oficial` |
| 4 | `co_categoria_tipo_atividade` | `bigint` | não |  | Código da categoria do tipo de atividade (reunião ou ação de saúde). |  | `oficial` |
| 5 | `ds_categoria_tipo_atividade` | `character varying(500)` | não |  | Descrição da categoria do tipo de atividade. |  | `oficial` |
| 6 | `co_ordem` | `integer` | não |  | Código para ordenação. |  | `oficial` |

Referenciada por: `tb_fat_atividade_coletiva`, `tb_fat_atvdd_coletiva_ext`, `tb_fat_atvdd_coletiva_int`, `tb_fat_atvdd_coletiva_part`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
