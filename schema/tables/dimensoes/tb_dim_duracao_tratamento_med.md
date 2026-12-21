# tb_dim_duracao_tratamento_med

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de unidade de medida da duração do tratamento medicamentoso (prescrições individuais e odontológicas).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_duracao_trat_med` | `bigint` | sim | PK | Chave primária sequencial da dimensão de medida da duração do tratamento. |  | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador da unidade de duração do tratamento. |  | `inferida` |
| 3 | `nu_duracao_tratamento_med` | `bigint` | não |  | Código numérico da unidade de medida da duração do tratamento. |  | `inferida` |
| 4 | `no_duracao_tratamento_med` | `character varying(255)` | não |  | Nome da unidade de duração do tratamento (observação: o comentário nativo do PEC 6.0.2 nesta coluna está incorreto por cópia de forma farmacêutica). |  | `inferida` |
| 5 | `no_duracao_tratamento_med_filt` | `character varying(255)` | não |  | Texto normalizado da unidade de duração para busca e filtro. |  | `inferida` |
| 6 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `campo` |

Referenciada por: `tb_fat_atd_ind_medicamentos`, `tb_fat_atend_odonto_medicament`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
