# tb_dim_catmat

Tipo: tabela  
Grupo: dimensoes  
Colunas: 7  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de medicamentos padronizados pelo CATMAT, referenciada nas prescrições de atendimentos individuais e odontológicos.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_catmat` | `bigint` | sim | PK | Chave primária sequencial da dimensão de medicamentos CATMAT. |  | `campo` |
| 2 | `co_catmat` | `character varying(20)` | não |  | Código CATMAT do medicamento. |  | `inferida` |
| 3 | `no_principio_ativo` | `character varying(400)` | não |  | Nome do princípio ativo do medicamento. |  | `campo` |
| 4 | `ds_concentracao` | `character varying(200)` | não |  | Descrição da concentração na qual o medicamento é distribuído. |  | `campo` |
| 5 | `ds_unidade_fornecimento` | `character varying(200)` | não |  | Descrição da unidade de fornecimento do medicamento. |  | `campo` |
| 6 | `co_dim_forma_farmaceutica` | `bigint` | não | FK → tb_dim_forma_farmaceutica | Chave estrangeira para tb_dim_forma_farmaceutica (forma farmacêutica do medicamento). |  | `inferida` |
| 7 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |

Referenciada por: `tb_fat_atd_ind_medicamentos`, `tb_fat_atend_odonto_medicament`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
