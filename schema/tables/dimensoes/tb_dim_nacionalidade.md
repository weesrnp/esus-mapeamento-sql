# tb_dim_nacionalidade

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de nacionalidade do cidadão (brasileira, naturalizado, estrangeiro), referenciada no cadastro individual e elegibilidade.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_nacionalidade` | `bigint` | sim | PK | Chave primária sequencial da dimensão de nacionalidade. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `co_nacionalidade` | `character varying(2)` | não |  | Código curto da nacionalidade. |  | `inferida` |
| 3 | `no_identificador` | `character varying(100)` | não |  | Identificador textual da nacionalidade. |  | `inferida` |
| 4 | `ds_nacionalidade` | `character varying(100)` | não |  | Descrição da nacionalidade. |  | `inferida` |
| 5 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `inferida` |

Referenciada por: `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
