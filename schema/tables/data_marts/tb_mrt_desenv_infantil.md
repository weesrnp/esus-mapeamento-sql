# tb_mrt_desenv_infantil

Tipo: tabela  
Grupo: data_marts  
Colunas: 21

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK |
| 3 | `nu_idade_primeira_conslt_anos` | `integer` | não |  |
| 4 | `nu_idade_primeira_conslt_meses` | `integer` | não |  |
| 5 | `nu_idade_primeira_conslt_dias` | `integer` | não |  |
| 6 | `nu_consultas_ate_24m` | `integer` | não |  |
| 7 | `nu_medicoes_peso_altura_24m` | `integer` | não |  |
| 8 | `nu_visitas_dom_24m` | `integer` | não |  |
| 11 | `dt_ultima_suplementacao_vit_a` | `date` | não |  |
| 12 | `nu_idade_ult_supl_vit_a_anos` | `integer` | não |  |
| 13 | `nu_idade_ult_supl_vit_a_meses` | `integer` | não |  |
| 14 | `nu_idade_ult_supl_vit_a_dias` | `integer` | não |  |
| 15 | `nu_doses_vit_a_6a11m` | `integer` | não |  |
| 16 | `nu_doses_vit_a_12a23m` | `integer` | não |  |
| 17 | `nu_doses_vit_a_24a59m` | `integer` | não |  |
| 18 | `dt_proxima_expiracao` | `date` | não |  |
| 19 | `dt_atualizacao` | `timestamp without time zone` | não |  |
| 20 | `dt_30_dias_vida` | `date` | não |  |
| 21 | `dt_6_meses_vida` | `date` | não |  |
| 22 | `dt_primeira_conslt_presencial` | `date` | não |  |
| 23 | `dt_primeira_visita_acs_tacs` | `date` | não |  |
| 24 | `dt_segunda_visita_acs_tacs` | `date` | não |  |
