# tb_dim_aldeia

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de aldeias indígenas, vinculada aos polos base e referenciada pelo cadastro domiciliar.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_aldeia` | `bigint` | sim | PK | Chave primária sequencial da dimensão de aldeia indígena. |  | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | não |  | Número identificador da aldeia. |  | `campo` |
| 3 | `ds_aldeia` | `character varying(100)` | não |  | Nome da aldeia indígena. |  | `campo` |
| 4 | `co_dim_polo_base` | `bigint` | não | FK → tb_dim_polo_base | Chave estrangeira para tb_dim_polo_base (polo base ao qual a aldeia está vinculada). |  | `campo` |
| 5 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |

Referenciada por: `tb_fat_cad_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
