# tb_dim_raca_cor

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena as opções de raça e cor do cidadão (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_raca_cor` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(50)` | não |  | Número identificador da raça/cor. |  | `oficial` |
| 3 | `nu_ms` | `character varying(50)` | não |  | Número identificador do Ministério da Saúde. |  | `oficial` |
| 4 | `ds_raca_cor` | `character varying(500)` | não |  | Descrição da raça/cor. |  | `oficial` |
| 5 | `co_ordem` | `integer` | não |  | Código para ordenação da raça/cor. |  | `oficial` |

Referenciada por: `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
