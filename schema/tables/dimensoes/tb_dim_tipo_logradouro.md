# tb_dim_tipo_logradouro

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os tipos de logradouro (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_logradouro` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador do tipo de logradouro. |  | `oficial` |
| 3 | `ds_tipo_logradouro` | `character varying(500)` | não |  | Descrição do tipo de logradouro. |  | `oficial` |
| 4 | `ds_filtro` | `character varying(255)` | não |  | Concatenação de campos para busca, sem acentos. |  | `oficial` |

Referenciada por: `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
