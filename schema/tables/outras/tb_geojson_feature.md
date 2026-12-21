# tb_geojson_feature

Tipo: tabela  
Grupo: outras  
Colunas: 8

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_geojson_feature` | `bigint` | sim | PK |
| 2 | `co_geojson_collection` | `bigint` | sim | FK → tb_geojson_collection |
| 3 | `ds_geometry` | `text` | sim |  |
| 4 | `ds_properties` | `text` | sim |  |
| 5 | `ds_metadados` | `text` | não |  |
| 6 | `ds_bbox` | `text` | não |  |
| 7 | `ds_geojson_id` | `text` | não |  |
| 8 | `nu_ordem` | `integer` | sim |  |
