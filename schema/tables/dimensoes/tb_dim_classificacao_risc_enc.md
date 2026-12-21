# tb_dim_classificacao_risc_enc

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de classificação de risco de encaminhamentos em atendimentos individuais e odontológicos.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_classific_risc_enc` | `bigint` | sim | PK | Chave primária sequencial da dimensão de classificação de risco de encaminhamento. |  | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador da classificação de risco no domínio de origem. |  | `inferida` |
| 3 | `co_classificacao_risco` | `bigint` | não |  | Código numérico da classificação de risco no PEC. |  | `inferida` |
| 4 | `no_classificacao_risco` | `character varying(255)` | não |  | Nome da classificação de risco do encaminhamento (observação: o comentário nativo do PEC 6.0.2 nesta coluna está incorreto por cópia de forma farmacêutica). |  | `inferida` |
| 5 | `no_classificacao_risco_filtro` | `character varying(255)` | não |  | Texto normalizado da classificação de risco para busca e filtro. |  | `inferida` |
| 6 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `campo` |

Referenciada por: `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atend_odonto_encaminham`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
