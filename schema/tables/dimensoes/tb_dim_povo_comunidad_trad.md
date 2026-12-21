# tb_dim_povo_comunidad_trad

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de povo ou comunidade tradicional, referenciada no cadastro individual.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_povo_comunidad_trad` | `bigint` | sim | PK | Chave primária sequencial da dimensão de povo ou comunidade tradicional. |  | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | não |  | Número identificador do povo ou comunidade tradicional. |  | `campo` |
| 3 | `ds_povo_comunidade_tradicional` | `character varying(100)` | não |  | Nome do povo ou comunidade tradicional. |  | `campo` |

Referenciada por: `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
