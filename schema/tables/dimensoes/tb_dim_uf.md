# tb_dim_uf

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena as Unidades Federativas do Brasil (dados importados do IBGE).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_uf` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `no_identificador` | `character varying(10)` | não |  | Identificador textual da UF. |  | `oficial` |
| 3 | `no_uf` | `character varying(500)` | não |  | Nome da UF. |  | `oficial` |
| 4 | `sg_uf` | `character varying(10)` | não |  | Sigla da UF. |  | `oficial` |
| 5 | `co_dim_pais` | `bigint` | não | FK → tb_dim_pais | Chave estrangeira para tb_dim_pais.co_seq_dim_pais (país ao qual a UF pertence). |  | `oficial` |
| 6 | `ds_filtro` | `character varying(255)` | não |  | Nome da UF sem acentos, usado em filtros. |  | `oficial` |

Referenciada por: `tb_dim_municipio`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
