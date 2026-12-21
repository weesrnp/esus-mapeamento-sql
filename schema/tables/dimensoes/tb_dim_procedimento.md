# tb_dim_procedimento

Tipo: tabela  
Grupo: dimensoes  
Colunas: 7  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena procedimentos da Tabela Unificada SIGTAP (referência LEDI) e códigos de ficha CDS, com hierarquia opcional via co_pai.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_procedimento` | `bigint` | sim | PK | Código de identificação sequencial. |  | `oficial` |
| 2 | `co_proced` | `character varying(100)` | não |  | Código do procedimento (pode aparecer como código SIGTAP ou código da ficha CDS; incluir ambos ao filtrar). |  | `campo` |
| 3 | `ds_proced` | `character varying(500)` | não |  | Descrição do procedimento. |  | `oficial` |
| 4 | `co_seq_dim_proced_ref_ab` | `bigint` | não |  | Código do procedimento AB referenciado ao procedimento SIGTAP. |  | `oficial` |
| 5 | `co_pai` | `bigint` | não | FK → tb_dim_procedimento | Auto-relacionamento para tb_dim_procedimento.co_seq_dim_procedimento (procedimento pai na hierarquia). |  | `inferida` |
| 6 | `st_registro_valido` | `integer` | não |  | Indica se o registro foi completado pelo reprocessamento noturno do DW com os dados do PEC. | NULL = pendente de reprocessamento; 1 = válido após busca no PEC (ignorar NULL e 0 em relatórios oficiais). | `oficial` |
| 7 | `ds_filtro` | `character varying(350)` | não |  | Concatenação entre código e descrição do procedimento, sem acentos, usada em filtros. |  | `oficial` |

Referenciada por: `tb_dim_procedimento`, `tb_fat_atd_ind_exames`, `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_dom_proced`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_proced`, `tb_fat_atividade_coletiva`, `tb_fat_atvdd_coletiva_ext`, `tb_fat_proced_atend_proced`, `tb_fat_solicitacao_oci`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
