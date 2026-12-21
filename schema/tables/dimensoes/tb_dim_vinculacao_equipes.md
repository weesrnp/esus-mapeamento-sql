# tb_dim_vinculacao_equipes

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os vínculos entre equipe principal e equipe vinculada (no esquema 6.0.2 contém apenas as chaves, sem nu_ine_* nem st_registro_valido citados no Bridge 8.7.5).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_vinculacao_equipes` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `co_dim_equipe_principal` | `bigint` | sim | FK → tb_dim_equipe | Chave estrangeira para tb_dim_equipe.co_seq_dim_equipe (equipe principal). |  | `oficial` |
| 3 | `co_dim_equipe_vinculada` | `bigint` | sim | FK → tb_dim_equipe | Chave estrangeira para tb_dim_equipe.co_seq_dim_equipe (equipe vinculada). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
