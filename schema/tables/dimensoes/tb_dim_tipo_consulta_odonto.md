# tb_dim_tipo_consulta_odonto

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena os tipos de consulta odontológica (referência LEDI). Por compatibilidade, inclui "Consulta de conclusão de tratamento" e "Não se aplica (NA)".

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tipo_cnsulta_odonto` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Número identificador do tipo de consulta odontológica. |  | `oficial` |
| 3 | `ds_tipo_consulta_odonto` | `character varying(500)` | não |  | Descrição do tipo de consulta odontológica. |  | `oficial` |
| 4 | `co_ordem` | `integer` | não |  | Código para ordenação. |  | `oficial` |

Referenciada por: `tb_fat_atendimento_odonto`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
