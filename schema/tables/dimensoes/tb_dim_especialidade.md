# tb_dim_especialidade

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de especialidades para encaminhamentos em atendimentos individuais e odontológicos.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_especialidade` | `bigint` | sim | PK | Chave primária sequencial da dimensão de especialidade. |  | `campo` |
| 2 | `ds_especialidade` | `character varying(100)` | não |  | Descrição da especialidade. |  | `inferida` |
| 3 | `ds_especialidade_filtro` | `character varying(100)` | não |  | Texto normalizado da especialidade para busca e filtro. |  | `inferida` |
| 4 | `co_especialidade` | `character varying(100)` | não |  | Código da especialidade. |  | `inferida` |
| 5 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |

Referenciada por: `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atend_odonto_encaminham`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
