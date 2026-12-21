# tb_dim_frequencia_alimentacao

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de frequência de alimentação diária (cadastro individual / situação de rua).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_frequencia_aliment` | `bigint` | sim | PK | Chave primária sequencial da dimensão de frequência de alimentação. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador da frequência de alimentação. |  | `inferida` |
| 3 | `ds_dim_frequencia_alimentacao` | `character varying(500)` | não |  | Descrição da frequência de alimentação (quantas vezes se alimenta ao dia). |  | `inferida` |
| 4 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `inferida` |

Referenciada por: `tb_fat_cad_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
