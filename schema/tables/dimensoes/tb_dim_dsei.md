# tb_dim_dsei

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `campo` (`nota_campo_pec_6.0.2`)

> Tabela de dimensão de Distritos Sanitários Especiais Indígenas (DSEI), hierarquicamente superior a tb_dim_polo_base.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_dsei` | `bigint` | sim | PK | Chave primária sequencial da dimensão de DSEI. |  | `campo` |
| 2 | `nu_identificador` | `character varying(10)` | não |  | Número identificador do DSEI. |  | `campo` |
| 3 | `ds_dsei` | `character varying(100)` | não |  | Nome do Distrito Sanitário Especial Indígena (DSEI). |  | `campo` |
| 4 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |

Referenciada por: `tb_dim_polo_base`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
