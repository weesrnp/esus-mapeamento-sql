# tb_dim_via_adm_vacina

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena as vias de administração de imunobiológicos/vacinas (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_via_adm_vacina` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(10)` | sim |  | Número identificador da via de administração. |  | `oficial` |
| 3 | `ds_via_adm` | `character varying(60)` | sim |  | Descrição da via de administração. |  | `oficial` |
| 4 | `co_ordem` | `bigint` | sim |  | Código para ordenação da via de administração. |  | `oficial` |

Referenciada por: `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
