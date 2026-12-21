# tb_dim_forma_farmaceutica

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de formas farmacêuticas, referenciada por tb_dim_catmat.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_forma_farmaceutica` | `bigint` | sim | PK | Chave primária sequencial da dimensão de forma farmacêutica. |  | `campo` |
| 2 | `co_forma_farmaceutica` | `character varying(10)` | não |  | Código da forma farmacêutica no PEC. |  | `campo` |
| 3 | `no_forma_farmaceutica` | `character varying(255)` | não |  | Nome da forma farmacêutica. |  | `campo` |
| 4 | `no_forma_farmaceutica_filtro` | `character varying(255)` | não |  | Texto normalizado da forma farmacêutica para busca e filtro. |  | `inferida` |
| 5 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |

Referenciada por: `tb_dim_catmat`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
