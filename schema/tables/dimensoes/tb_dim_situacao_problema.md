# tb_dim_situacao_problema

Tipo: tabela  
Grupo: dimensoes  
Colunas: 3  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena as situações de um problema ou condição na lista do cidadão (referência LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_situacao` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(2)` | sim |  | Número identificador da situação do problema ou condição. | 0 = ativo; 1 = latente. | `campo` |
| 3 | `ds_situacao_problema` | `character varying(50)` | sim |  | Descrição da situação do problema ou condição. |  | `oficial` |

Referenciada por: `tb_fat_atd_ind_problemas`, `tb_fat_atend_dom_prob_cond`, `tb_fat_atend_odonto_problemas`, `tb_fat_problema_condicao`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
