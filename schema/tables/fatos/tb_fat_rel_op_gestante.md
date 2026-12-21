# tb_fat_rel_op_gestante

Tipo: tabela  
Grupo: fatos  
Colunas: 16  
Fonte: `inferida` (`inferida`)

> Tabela operacional de acompanhamento de gestantes e puérperas por cidadão, reunindo marcos da gestação, puerpério, consultas, visitas, vacina e VDRL.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_rel_op_gestante` | `bigint` | sim | PK | Chave primária sequencial do registro operacional de gestante. |  | `inferida` |
| 2 | `co_fat_cidadao_pec` | `bigint` | sim | FK → tb_fat_cidadao_pec | Chave do cidadão no DW (tb_fat_cidadao_pec.co_seq_fat_cidadao_pec). |  | `inferida` |
| 3 | `co_gestacao` | `integer` | não |  | Identificador numérico da gestação acompanhada. |  | `inferida` |
| 4 | `co_peso` | `integer` | não |  | Indicador/código relacionado à avaliação de peso da gestante. |  | `inferida` |
| 5 | `dt_inicio_gestacao` | `date` | não |  | Data de início da gestação. |  | `inferida` |
| 6 | `dt_inicio_puerperio` | `date` | não |  | Data de início do período de puerpério. |  | `inferida` |
| 7 | `dt_fim_puerperio` | `date` | não |  | Data de término do período de puerpério. |  | `inferida` |
| 8 | `dt_fao_ultimo` | `date` | não |  | Data do último atendimento odontológico (FAO) no acompanhamento. |  | `inferida` |
| 9 | `dt_fvd_ultimo` | `date` | não |  | Data da última visita domiciliar (FVD) no acompanhamento. |  | `inferida` |
| 10 | `st_ultima_vacina_em_dia` | `integer` | não |  | Indica se a situação vacinal mais recente da gestante está em dia. |  | `inferida` |
| 11 | `st_solicitacao_vdrl` | `integer` | não |  | Indica se houve solicitação de exame VDRL (sífilis). |  | `inferida` |
| 12 | `st_avaliacao_vdrl` | `integer` | não |  | Indica se houve avaliação de resultado de exame VDRL (sífilis). |  | `inferida` |
| 13 | `dt_fai_dum` | `date` | não |  | Data da última menstruação (DUM) registrada em atendimento individual (FAI). |  | `inferida` |
| 14 | `dt_ultima_fai_pre_natal` | `date` | não |  | Data do último atendimento individual (FAI) de pré-natal. |  | `inferida` |
| 15 | `dt_fai_puerperio` | `date` | não |  | Data do atendimento individual (FAI) de puerpério. |  | `inferida` |
| 16 | `nu_idade_gestacional` | `integer` | não |  | Idade gestacional registrada no acompanhamento operacional. |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
