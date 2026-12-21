# tb_procedimento_esus_reg

Tipo: tabela  
Grupo: outras  
Colunas: 6

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_procedimento_esus_reg` | `bigint` | sim | PK |
| 2 | `co_procedimento_interno` | `bigint` | sim |  |
| 3 | `co_interno` | `character varying(30)` | não |  |
| 4 | `co_unificado` | `character varying(30)` | não |  |
| 5 | `no_procedimento` | `character varying(255)` | sim |  |
| 6 | `no_procedimento_filtro` | `character varying(255)` | sim |  |

Referenciada por: `tb_solic_item_esus_reg`, `tb_solicitacao_esus_reg`
