# tb_dim_tipo_atendimento

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os tipos de atendimento (referência LEDI), incluindo a opção "Consultas" e agrupamento hierárquico via co_dim_tipo_atendimento_pai. Os códigos variam entre versões: confirmar pela descrição antes de fixar listas.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_atendimento` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador do tipo de atendimento (códigos podem variar entre versões). |  | `oficial` |
| 3 | `ds_tipo_atendimento` | `character varying(500)` | não |  | Descrição do tipo de atendimento. Usada para distinguir demanda programada (agendada, cuidado continuado) de espontânea (escuta inicial/orientação, consulta no dia, urgência). |  | `campo` |
| 4 | `co_dim_tipo_atendimento_pai` | `bigint` | não | FK → tb_dim_tipo_atendimento | Auto-relacionamento para tb_dim_tipo_atendimento.co_seq_dim_tipo_atendimento usado no agrupamento hierárquico. |  | `oficial` |
| 5 | `co_ordem` | `integer` | não |  | Código para ordenação. |  | `oficial` |
| 6 | `ds_filtro` | `character varying(255)` | não |  | Concatenação de campos para busca, sem acentos. |  | `oficial` |

Referenciada por: `tb_dim_tipo_atendimento`, `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_proced`, `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
