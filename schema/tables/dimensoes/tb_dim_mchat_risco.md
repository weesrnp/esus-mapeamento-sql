# tb_dim_mchat_risco

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `campo` (`nota_campo_pec_6.0.2`)

> Tabela de dimensão de classificação de risco do instrumento M-CHAT (triagem de desenvolvimento infantil/TEA).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_mchat_risco` | `bigint` | sim | PK | Chave primária sequencial da dimensão de risco do M-CHAT. |  | `campo` |
| 2 | `nu_identificador` | `character varying(1)` | sim |  | Identificador único da faixa/categoria de risco do M-CHAT. |  | `campo` |
| 3 | `ds_risco` | `character varying(60)` | sim |  | Descrição do nível de risco do M-CHAT. |  | `campo` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
