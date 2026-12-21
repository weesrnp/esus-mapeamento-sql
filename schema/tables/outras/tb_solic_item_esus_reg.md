# tb_solic_item_esus_reg

Tipo: tabela  
Grupo: outras  
Colunas: 3

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_solic_item_esus_reg` | `bigint` | sim | PK |
| 2 | `co_solicitacao_esus_reg` | `bigint` | sim | FK → tb_solicitacao_esus_reg |
| 3 | `co_procedimento_esus_reg` | `bigint` | sim | FK → tb_procedimento_esus_reg |
