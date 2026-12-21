# tb_dim_tipo_escolaridade

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os níveis de escolaridade do cidadão (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_escolaridade` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador do tipo de escolaridade. |  | `oficial` |
| 3 | `ds_dim_tipo_escolaridade` | `character varying(500)` | não |  | Descrição do tipo de escolaridade. |  | `oficial` |
| 4 | `co_ordem` | `integer` | não |  | Código para ordenação. |  | `oficial` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Concatenação de campos para busca, sem acentos. |  | `oficial` |

Referenciada por: `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
