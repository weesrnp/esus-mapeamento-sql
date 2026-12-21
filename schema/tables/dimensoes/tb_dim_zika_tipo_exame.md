# tb_dim_zika_tipo_exame

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `inferida` (`inferida`)

> Dimensão de tipos de exame relacionados à investigação de Zika/microcefalia. Não consta na documentação de dimensões do Bridge 8.7.5.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_zika_tipo_exame` | `bigint` | sim | PK | Código de identificação sequencial. |  | `inferida` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Identificador do tipo de exame de Zika/microcefalia. |  | `inferida` |
| 3 | `no_zika_tipo_exame` | `character varying(255)` | não |  | Nome descritivo do tipo de exame. |  | `inferida` |
| 4 | `no_zika_tipo_exame_filtro` | `character varying(255)` | não |  | Nome do tipo de exame sem acentos, usado em filtros. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
