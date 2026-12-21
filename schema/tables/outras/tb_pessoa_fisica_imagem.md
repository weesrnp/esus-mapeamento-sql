# tb_pessoa_fisica_imagem

Tipo: tabela  
Grupo: outras  
Colunas: 5

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_pessoa_fisica_imagem` | `bigint` | sim | PK |
| 2 | `im_icone` | `bytea` | não |  |
| 3 | `im_conteudo` | `bytea` | não |  |
| 4 | `co_cidadao` | `bigint` | não | FK → tb_cidadao |
| 5 | `no_tipo_imagem` | `character varying(24)` | não |  |
