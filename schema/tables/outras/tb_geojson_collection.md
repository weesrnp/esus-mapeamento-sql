# tb_geojson_collection

Tipo: tabela  
Grupo: outras  
Colunas: 4

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_geojson_collection` | `bigint` | sim | PK |
| 2 | `no_colecao` | `character varying(255)` | sim |  |
| 3 | `ds_bbox` | `text` | não |  |
| 4 | `ds_metadados` | `text` | não |  |

Referenciada por: `tb_geojson_feature`, `tb_poligono_territorio`
