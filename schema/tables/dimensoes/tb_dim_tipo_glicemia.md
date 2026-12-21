# tb_dim_tipo_glicemia

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os momentos de coleta da glicemia capilar (referência TipoGlicemiaCapilar do LEDI).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_glicemia` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `ds_tipo_glicemia` | `character varying(100)` | não |  | Descrição do tipo de glicemia capilar. |  | `oficial` |
| 3 | `ds_tipo_glicemia_filtro` | `character varying(100)` | não |  | Descrição do tipo de glicemia capilar sem acentos, usada em filtros. |  | `oficial` |
| 4 | `co_ordem` | `integer` | não |  | Código para ordenação. |  | `oficial` |
| 5 | `nu_identificador` | `character varying(100)` | não |  | Número identificador do tipo de glicemia capilar. |  | `oficial` |

Referenciada por: `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_proced_atend`, `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
