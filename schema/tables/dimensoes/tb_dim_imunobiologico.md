# tb_dim_imunobiologico

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de imunobiológicos (vacinas e soros), referenciada em tb_fat_vacinacao_vacina e desnormalizada em tb_mrt_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_imunobiologico` | `bigint` | sim | PK | Chave primária sequencial da dimensão de imunobiológico (não confundir com nu_identificador do SI-PNI). | Ex.: co_seq 57 corresponde à vacina de dengue, enquanto dTpa adulto tem nu_identificador = '57' (co_seq 9) | `campo` |
| 2 | `nu_identificador` | `character varying(255)` | não |  | Código identificador do imunobiológico no SI-PNI (desnormalizado em tb_mrt_vacina.nu_identificador_imuno). | Ex.: '42' = Pentavalente; '22' = VIP; '26' = Pneumo 10; '57' = dTpa adulto | `oficial` |
| 3 | `sg_imunobiologico` | `character varying(255)` | não |  | Sigla do imunobiológico (desnormalizada em tb_mrt_vacina.sg_imunobiologico). |  | `oficial` |
| 4 | `no_imunobiologico` | `character varying(255)` | não |  | Nome completo do imunobiológico (desnormalizado em tb_mrt_vacina.no_imunobiologico). |  | `oficial` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |
| 6 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |

Referenciada por: `tb_fat_vacinacao_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
