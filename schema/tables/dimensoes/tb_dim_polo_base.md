# tb_dim_polo_base

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `campo` (`nota_campo_pec_6.0.2`)

> Tabela de dimensão de polos base de saúde indígena, vinculada a tb_dim_dsei e referenciada por tb_dim_aldeia.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_polo_base` | `bigint` | sim | PK | Chave primária sequencial da dimensão de polo base. |  | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | não |  | Número identificador do polo base. |  | `campo` |
| 3 | `ds_polo_base` | `character varying(100)` | não |  | Nome do polo base. |  | `campo` |
| 4 | `co_dim_dsei` | `bigint` | não | FK → tb_dim_dsei | Chave estrangeira para tb_dim_dsei (DSEI ao qual o polo base está vinculado). |  | `campo` |
| 5 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |

Referenciada por: `tb_dim_aldeia`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
