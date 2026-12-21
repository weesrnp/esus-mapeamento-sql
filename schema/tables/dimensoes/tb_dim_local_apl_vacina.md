# tb_dim_local_apl_vacina

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de locais anatômicos de aplicação da vacina, referenciada em tb_fat_vacinacao_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_local_apl_vacina` | `bigint` | sim | PK | Chave primária sequencial da dimensão de local de aplicação de vacina. |  | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | sim |  | Identificador único do local de aplicação. |  | `campo` |
| 3 | `ds_local_apl_vacina` | `character varying(60)` | sim |  | Descrição do local anatômico de aplicação da vacina. |  | `campo` |
| 4 | `co_ordem` | `bigint` | sim |  | Ordem de exibição do local de aplicação. |  | `campo` |

Referenciada por: `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
