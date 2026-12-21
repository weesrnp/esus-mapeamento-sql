# tb_dim_tipo_endereco

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os tipos de endereço do domicílio.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_endereco` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(10)` | sim |  | Número identificador do tipo de endereço. |  | `oficial` |
| 3 | `ds_tipo_endereco` | `character varying(100)` | sim |  | Descrição do tipo de endereço. |  | `oficial` |
| 4 | `co_ordem` | `integer` | sim |  | Código para ordenação. |  | `oficial` |

Referenciada por: `tb_fat_cad_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
