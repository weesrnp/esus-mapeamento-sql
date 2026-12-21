# tb_mrt_hipertensao

Tipo: tabela  
Grupo: data_marts  
Colunas: 11  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Acompanhamento corrente de cidadãos com hipertensão (st_hipertensao = 1 em tb_mrt_condicoes_saude). Consolida consultas, medições de pressão arterial, medição recente de peso/altura e visitas domiciliares de ACS/TACS em janela de 36 meses.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 2 | `st_problema_ativo` | `integer` | não |  | Indica se hipertensão consta como problema ativo na evolução mais recente de tb_fat_problema_condicao. | 0 - Não; 1 - Sim | `oficial` |
| 3 | `dt_ultima_consulta_hipertensao` | `date` | não |  | Data da última consulta médica ou de enfermagem com CIAP2 ou CID10 do grupo de hipertensão. |  | `oficial` |
| 4 | `nu_consultas_hipert_36_meses` | `integer` | não |  | Quantidade de consultas com médico ou enfermeiro com CIAP2 ou CID10 de hipertensão nos últimos 36 meses a partir do processamento. |  | `oficial` |
| 5 | `dt_penultima_visita_dom_hipert` | `date` | não |  | Data da visita domiciliar de ACS/TACS com motivo hipertensão mais recente feita 30 ou mais dias antes da última, nos últimos 36 meses. | Regra 5.6.8: apenas CBO 515105 ou 322255; visitas intermediárias com intervalo < 30 dias entram apenas na contagem. | `oficial` |
| 6 | `dt_ultima_visita_dom_hipert` | `date` | não |  | Data da última visita domiciliar de ACS/TACS com motivo hipertensão nos últimos 36 meses. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 7 | `nu_visitas_dom_hipert_36_meses` | `integer` | não |  | Quantidade de visitas domiciliares de ACS/TACS com motivo hipertensão nos últimos 36 meses. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 8 | `nu_medicoes_pa_36_meses` | `integer` | não |  | Quantidade de medições de pressão arterial nos últimos 36 meses, sem filtro de CIAP2 ou CID10, vindas de procedimentos, atendimento individual, odonto e visita domiciliar. |  | `oficial` |
| 9 | `dt_proxima_expiracao` | `date` | não |  | Data em que a consulta ou visita mais antiga sai da janela de 36 meses. Nula quando não há dados na janela. |  | `oficial` |
| 10 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |
| 11 | `dt_ultima_medicao_peso_altura` | `date` | não |  | Dia mais recente, nos últimos 12 meses a partir do processamento, com registro de peso e de altura no mesmo atendimento ou em atendimentos diferentes. | Adicionado na 5.6.8 (regra por dia). | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
