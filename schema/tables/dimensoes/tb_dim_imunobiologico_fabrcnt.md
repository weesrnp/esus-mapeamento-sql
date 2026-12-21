# tb_dim_imunobiologico_fabrcnt

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `campo` (`nota_campo_pec_6.0.2`)

> Tabela de dimensão de fabricantes de imunobiológicos, referenciada em tb_fat_vacinacao_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_imunobiol_fabrc` | `bigint` | sim | PK | Chave primária sequencial da dimensão de fabricante de imunobiológico. |  | `campo` |
| 2 | `no_fabricante` | `character varying(255)` | sim |  | Nome do fabricante informado na vacinação. |  | `campo` |
| 3 | `ds_filtro` | `character varying(255)` | sim |  | Nome do fabricante normalizado para busca e deduplicação. |  | `campo` |
| 4 | `co_rnds` | `character varying(10)` | não |  | Código do fabricante na RNDS. |  | `campo` |
| 5 | `sg_fabricante` | `character varying(255)` | não |  | Sigla do fabricante. |  | `campo` |
| 6 | `sg_fabricante_filtro` | `character varying(255)` | não |  | Sigla do fabricante normalizada para filtro. |  | `campo` |

Referenciada por: `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
