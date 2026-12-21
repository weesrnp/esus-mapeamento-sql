# tb_dim_local_atendimento

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de locais de atendimento (ex.: UBS, domicílio, escola), referenciada em 7 tabelas fato.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_local_atendimento` | `bigint` | sim | PK | Chave primária sequencial da dimensão de local de atendimento. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador do local de atendimento. |  | `inferida` |
| 3 | `ds_local_atendimento` | `character varying(500)` | não |  | Descrição do local onde ocorreu o atendimento. |  | `inferida` |
| 4 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `inferida` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |

Referenciada por: `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_marca_consumo_alimnt`, `tb_fat_proced_atend`, `tb_fat_proced_atend_proced`, `tb_fat_vacinacao`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
