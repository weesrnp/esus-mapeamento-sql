# tb_dim_inep

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de estabelecimentos de ensino do INEP, referenciada em tb_fat_atividade_coletiva (ex.: ações do PSE).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_inep` | `bigint` | sim | PK | Chave primária sequencial da dimensão de estabelecimento INEP. |  | `campo` |
| 2 | `nu_identificador` | `character varying(8)` | não |  | Código INEP do estabelecimento (pode ou não corresponder a estabelecimento cadastrado no sistema). |  | `campo` |
| 3 | `no_estabelecimento` | `character varying(200)` | não |  | Nome/descrição do estabelecimento de ensino. |  | `campo` |
| 4 | `st_registro_valido` | `integer` | não |  | Indica se o estabelecimento está cadastrado no sistema. | 0 = não; 1 = sim | `campo` |

Referenciada por: `tb_fat_atividade_coletiva`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
