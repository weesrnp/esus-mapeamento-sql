# tb_dim_estado_civil

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de estado civil do cidadão, referenciada em tb_fat_cad_individual.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_estado_civil` | `bigint` | sim | PK | Chave primária sequencial da dimensão de estado civil (observação: o comentário nativo do PEC 6.0.2 nesta coluna menciona incorretamente 'tipo sanguíneo'). |  | `inferida` |
| 2 | `nu_identificador` | `character varying(255)` | não |  | Código identificador do estado civil. |  | `inferida` |
| 3 | `no_estado_civil` | `character varying(255)` | não |  | Descrição do estado civil. |  | `inferida` |
| 4 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `inferida` |

Referenciada por: `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
