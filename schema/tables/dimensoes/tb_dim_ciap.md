# tb_dim_ciap

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão da Classificação Internacional de Atenção Primária (CIAP-2), usada para problemas/condições e encaminhamentos.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_ciap` | `bigint` | sim | PK | Chave primária sequencial da dimensão de CIAP-2. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_ciap` | `character varying(10)` | não |  | Código CIAP-2 (ex.: 'K86', 'K87', 'T90', 'A28', 'P70', 'P20'). |  | `campo` |
| 3 | `no_ciap` | `character varying(500)` | não |  | Descrição do problema, queixa ou motivo de consulta no CIAP-2. |  | `inferida` |
| 4 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |

Referenciada por: `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atd_ind_problemas`, `tb_fat_atend_dom_prob_cond`, `tb_fat_atend_odonto_problemas`, `tb_fat_cuidado_compartilhado`, `tb_fat_problema_condicao`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
