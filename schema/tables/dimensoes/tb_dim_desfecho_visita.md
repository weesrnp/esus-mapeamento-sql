# tb_dim_desfecho_visita

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de desfecho de visitas domiciliares e territoriais (tb_fat_visita_domiciliar).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_desfecho_visita` | `bigint` | sim | PK | Chave primária sequencial da dimensão de desfecho de visita. | O id pode variar entre versões; em consultas analíticas recomenda-se filtrar por ds_desfecho_visita (ex.: lower(ds_desfecho_visita) ~ 'realizad') | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador do desfecho da visita. |  | `inferida` |
| 3 | `ds_desfecho_visita` | `character varying(500)` | não |  | Descrição do desfecho da visita (ex.: visita realizada, recusada, ausente). |  | `campo` |
| 4 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `inferida` |

Referenciada por: `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
