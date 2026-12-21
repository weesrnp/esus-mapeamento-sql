# tb_dim_racionalidade_saude

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena as racionalidades em saúde (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_racionalidade_saude` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador da racionalidade em saúde. |  | `oficial` |
| 3 | `no_racionalidade_saude` | `character varying(500)` | não |  | Nome da racionalidade em saúde. |  | `oficial` |
| 4 | `co_ordem` | `integer` | não |  | Código para ordenação da racionalidade em saúde. |  | `oficial` |

Referenciada por: `tb_fat_atendimento_individual`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
