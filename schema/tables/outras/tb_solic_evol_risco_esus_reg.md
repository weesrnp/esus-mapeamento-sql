# tb_solic_evol_risco_esus_reg

Tipo: tabela  
Grupo: outras  
Colunas: 7

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_solic_evol_risco_esreg` | `bigint` | sim | PK |
| 2 | `co_solicitacao_esus_reg` | `bigint` | sim | FK → tb_solicitacao_esus_reg |
| 3 | `co_risco_anterior` | `bigint` | sim | FK → tb_classif_risco_esus_reg |
| 4 | `co_risco_novo` | `bigint` | sim | FK → tb_classif_risco_esus_reg |
| 5 | `dt_alteracao` | `timestamp without time zone` | sim |  |
| 6 | `ds_justificativa` | `text` | não |  |
| 7 | `nu_cpf_operador` | `character varying(11)` | não |  |
