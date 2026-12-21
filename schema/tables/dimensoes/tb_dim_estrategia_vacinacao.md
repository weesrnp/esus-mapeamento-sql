# tb_dim_estrategia_vacinacao

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de estratégia de vacinação (ex.: rotina, campanha, bloqueio), referenciada em tb_fat_vacinacao_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_estrategia_vacnacao` | `bigint` | sim | PK | Chave primária sequencial da dimensão de estratégia de vacinação. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | não |  | Código identificador da estratégia de vacinação. |  | `inferida` |
| 3 | `nu_estrategia_vacinacao` | `character varying(255)` | não |  | Código da estratégia de vacinação no domínio de origem. |  | `inferida` |
| 4 | `no_estrategia_vacinacao` | `character varying(255)` | não |  | Nome/descrição da estratégia de vacinação. |  | `inferida` |

Referenciada por: `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
