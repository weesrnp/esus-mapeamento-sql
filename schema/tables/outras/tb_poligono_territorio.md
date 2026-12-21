# tb_poligono_territorio

Tipo: tabela  
Grupo: outras  
Colunas: 15

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_poligono_territorio` | `bigint` | sim | PK |
| 2 | `no_poligono` | `character varying(255)` | sim |  |
| 3 | `ds_descricao` | `character varying(255)` | sim |  |
| 4 | `co_geojson_collection` | `bigint` | sim | FK → tb_geojson_collection |
| 5 | `dt_criacao` | `timestamp without time zone` | sim |  |
| 6 | `tp_visibilidade` | `character varying(16)` | sim |  |
| 7 | `co_equipe_autor` | `bigint` | não | FK → tb_equipe |
| 8 | `co_lotacao_autor` | `bigint` | sim | FK → tb_lotacao |
| 9 | `co_unidade_saude_autor` | `bigint` | sim | FK → tb_unidade_saude |
| 10 | `dt_atualizacao` | `timestamp without time zone` | não |  |
| 11 | `co_lotacao_atualizacao` | `bigint` | não | FK → tb_lotacao |
| 12 | `co_categoria_camada_terr` | `bigint` | sim | FK → tb_categoria_camada_territorio |
| 13 | `no_poligono_filtro` | `character varying(255)` | sim |  |
| 14 | `tp_cor` | `character varying(16)` | sim |  |
| 15 | `nu_opacidade` | `integer` | sim |  |
