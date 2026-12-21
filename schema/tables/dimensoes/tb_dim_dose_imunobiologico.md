# tb_dim_dose_imunobiologico

Tipo: tabela  
Grupo: dimensoes  
Colunas: 7  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de dose de imunobiológico (ex.: D1, D2, D3, DU, reforço), referenciada por tb_fat_vacinacao_vacina e desnormalizada em tb_mrt_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_dose_imunobiologico` | `bigint` | sim | PK | Chave primária sequencial da dimensão de dose de imunobiológico. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_identificador` | `character varying(255)` | não |  | Código identificador da dose no domínio de origem/SI-PNI. |  | `inferida` |
| 3 | `sg_dose_imunobiologico` | `character varying(255)` | não |  | Sigla da dose de imunobiológico (ex.: 'D1', 'D2', 'D3'). |  | `campo` |
| 4 | `no_dose_imunobiologico` | `character varying(255)` | não |  | Nome completo da dose de imunobiológico (desnormalizado em tb_mrt_vacina.no_dose). |  | `oficial` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |
| 6 | `nu_ordem` | `integer` | não |  | Ordem numérica da dose para ordenação na exibição (desnormalizada em tb_mrt_vacina.nu_ordem_dose). |  | `oficial` |
| 7 | `no_apresentacao_dose` | `character varying(255)` | não |  | Rótulo de apresentação da dose na interface e relatórios. |  | `inferida` |

Referenciada por: `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
