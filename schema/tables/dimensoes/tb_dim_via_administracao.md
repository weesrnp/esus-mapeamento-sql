# tb_dim_via_administracao

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena as vias de administração de medicamentos (referência viaAdministracao do LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_via_administracao` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador da via de administração. |  | `oficial` |
| 3 | `no_via_administracao` | `character varying(255)` | não |  | Nome/descrição da via de administração (no Bridge 8.7.5 aparece grafada como ds_via_administracao). |  | `inferida` |
| 4 | `no_via_administracao_filtro` | `character varying(255)` | não |  | Nome da via de administração sem acentos, usado em filtros. |  | `oficial` |
| 5 | `co_ordem` | `integer` | não |  | Código para ordenação. |  | `oficial` |

Referenciada por: `tb_fat_atd_ind_medicamentos`, `tb_fat_atend_odonto_medicament`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
