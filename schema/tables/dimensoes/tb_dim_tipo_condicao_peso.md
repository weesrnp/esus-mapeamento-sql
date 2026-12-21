# tb_dim_tipo_condicao_peso

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena as opções de autoavaliação do cidadão sobre o próprio peso (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_condicao_peso` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador da condição de peso. |  | `oficial` |
| 3 | `ds_dim_tipo_condicao_peso` | `character varying(500)` | não |  | Descrição da condição de peso. |  | `oficial` |
| 4 | `co_ordem` | `integer` | não |  | Código para ordenação. |  | `oficial` |

Referenciada por: `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
