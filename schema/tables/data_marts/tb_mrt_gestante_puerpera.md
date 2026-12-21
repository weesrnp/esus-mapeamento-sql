# tb_mrt_gestante_puerpera

Tipo: tabela  
Grupo: data_marts  
Colunas: 29  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Acompanhamento corrente do pré-natal e puerpério (st_gestante_puerpera = 1 em tb_mrt_condicoes_saude). Reúne datas da gestação, consultas, medições, exames por trimestre, atendimentos odontológicos e visitas domiciliares de ACS/TACS. Vacina dTpa fica em tb_mrt_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 2 | `dt_ultima_dum` | `date` | não |  | Data da última menstruação (DUM) registrada no atendimento individual médico ou de enfermagem. |  | `oficial` |
| 3 | `dt_desfecho_gestacao` | `date` | não |  | Data do desfecho da gestação registrada no pré-natal. Na ausência, usa a data de fim do problema do grupo de desfecho e, por fim, a data do atendimento. |  | `oficial` |
| 4 | `dt_fim_puerperio` | `date` | não |  | Data de fim do puerpério, calculada como dt_desfecho_gestacao somada a 42 dias. |  | `oficial` |
| 5 | `dt_inicio_gestacao_eco` | `date` | não |  | Data de início da gestação estimada a partir do resultado de ecografia obstétrica. |  | `oficial` |
| 6 | `st_alto_risco` | `integer` | não |  | Indica se houve avaliação de CIAP2 ou CID10 do grupo de alto risco gestacional dentro da gestação. | 0 - Risco habitual; 1 - Alto risco | `oficial` |
| 7 | `tp_fonte_idade_gestacional` | `character varying(3)` | não |  | Fonte selecionada no pré-natal (ou registro tardio) para cálculo da idade gestacional. | DUM (data da última menstruação) \| US (ecografia obstétrica) | `oficial` |
| 8 | `dt_dpp_cronologica` | `date` | não |  | Data provável do parto cronológica, calculada como dt_ultima_dum somada a 280 dias. |  | `oficial` |
| 9 | `dt_dpp_ecografica` | `date` | não |  | Data provável do parto obtida do resultado da ecografia obstétrica. |  | `oficial` |
| 10 | `nu_consultas_prim_12_sem` | `integer` | não |  | Quantidade de consultas de pré-natal (médico ou enfermeiro, com CIAP2/CID10 de pré-natal) nas primeiras 12 semanas de gestação. |  | `oficial` |
| 11 | `nu_consultas_pre_natal` | `integer` | não |  | Total de consultas de pré-natal com médico ou enfermeiro durante o período da gestação. |  | `oficial` |
| 13 | `nu_consultas_puerperio` | `integer` | não |  | Quantidade de consultas com médico ou enfermeiro no puerpério, com CIAP2/CID10 de desfecho ou CID10 Z37/Z38. | Regra 5.6.8: inclui CID10 Z370, Z371, Z372, Z373, Z374, Z375, Z376, Z377, Z379 e Z38. | `oficial` |
| 14 | `dt_ult_consulta_pre_natal` | `date` | não |  | Data da última consulta de pré-natal realizada durante o período da gestação. |  | `oficial` |
| 15 | `dt_ult_consulta_puerperio` | `date` | não |  | Data da última consulta no período de puerpério, considerando também os CID10 Z37 e Z38. | Regra 5.6.8: inclui CID10 Z370-Z377, Z379 e Z38. | `oficial` |
| 16 | `nu_medicoes_pa` | `integer` | não |  | Quantidade de medições de pressão arterial realizadas durante o período da gestação. |  | `oficial` |
| 17 | `nu_medicoes_peso_altura` | `integer` | não |  | Quantidade de dias da gestação com registro de peso e de altura, no mesmo atendimento ou em atendimentos diferentes. | Regra 5.6.8: contagem por dia (dois atendimentos com peso e altura no mesmo dia contam como 1). | `oficial` |
| 18 | `nu_medicoes_altura_uterina` | `integer` | não |  | Quantidade de medições de altura uterina registradas no pré-natal (e registro tardio) durante a gestação. |  | `oficial` |
| 19 | `st_sifilis_1_tri` | `integer` | não |  | Situação do exame/procedimento de sífilis no 1º trimestre da gestação. | 0 - Não; 1 - Sim; 2 - Não se aplica | `oficial` |
| 20 | `st_sifilis_3_tri` | `integer` | não |  | Situação do exame/procedimento de sífilis no 3º trimestre da gestação. | 0 - Não; 1 - Sim; 2 - Não se aplica | `oficial` |
| 21 | `st_hiv_1_tri` | `integer` | não |  | Situação do exame/procedimento de HIV no 1º trimestre da gestação. | 0 - Não; 1 - Sim; 2 - Não se aplica | `oficial` |
| 22 | `st_hiv_3_tri` | `integer` | não |  | Situação do exame/procedimento de HIV no 3º trimestre da gestação. | 0 - Não; 1 - Sim; 2 - Não se aplica | `oficial` |
| 23 | `st_hepatite_b_1_tri` | `integer` | não |  | Situação do exame/procedimento de hepatite B no 1º trimestre da gestação. | 0 - Não; 1 - Sim; 2 - Não se aplica | `oficial` |
| 24 | `st_hepatite_c_1_tri` | `integer` | não |  | Situação do exame/procedimento de hepatite C no 1º trimestre da gestação. | 0 - Não; 1 - Sim; 2 - Não se aplica | `oficial` |
| 25 | `nu_visitas_dom_pre_natal` | `integer` | não |  | Quantidade de visitas domiciliares de ACS ou TACS com motivo gestante durante o período da gestação. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 27 | `dt_proxima_expiracao` | `date` | não |  | Data de reprocessamento automático correspondente ao início do 3º trimestre (DUM + 196 dias) para gestações no 1º ou 2º trimestre. Nula após o desfecho ou quando já está no 3º trimestre. |  | `oficial` |
| 28 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |
| 29 | `nu_idade_gestacional_desfecho` | `integer` | não |  | Idade gestacional, em dias, na data do desfecho, calculada a partir da fonte em tp_fonte_idade_gestacional. Nula sem desfecho ou sem data de início da gestação. | Adicionado na 5.5.35. | `oficial` |
| 30 | `nu_visitas_puerperio_acs_tacs` | `integer` | não |  | Quantidade de visitas domiciliares de ACS ou TACS com motivo puérpera no período de puerpério. | Adicionado na 5.6.8; substitui nu_visitas_dom_puerperio. Apenas CBO 515105 ou 322255. | `oficial` |
| 31 | `nu_consultas_odonto_cd_tsb` | `integer` | não |  | Quantidade de atendimentos odontológicos individuais de cirurgião-dentista ou TSB durante a gestação. Zero quando não há início da gestação. | Adicionado na 5.6.8; substitui nu_consultas_odonto. | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
