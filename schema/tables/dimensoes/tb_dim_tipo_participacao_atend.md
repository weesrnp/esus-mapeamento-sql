# tb_dim_tipo_participacao_atend

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `inferida` (`inferida`)

> Dimensão da forma de participação no atendimento (referenciada por tb_fat_atendimento_individual e tb_fat_atendimento_odonto). Não consta na documentação de dimensões do Bridge 8.7.5.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tp_particip_atend` | `bigint` | sim | PK | Código de identificação sequencial. |  | `inferida` |
| 2 | `nu_identificador` | `character varying(100)` | sim |  | Identificador do tipo/forma de participação no atendimento. |  | `inferida` |
| 3 | `no_tipo_participacao_atend` | `character varying(255)` | sim |  | Nome descritivo da forma de participação no atendimento. |  | `inferida` |

Referenciada por: `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
