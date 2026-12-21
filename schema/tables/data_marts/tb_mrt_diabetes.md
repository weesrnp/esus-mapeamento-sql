# tb_mrt_diabetes

Tipo: tabela  
Grupo: data_marts  
Colunas: 14  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Acompanhamento corrente de cidadãos com diabetes (st_diabetes = 1 em tb_mrt_condicoes_saude). Consolida consultas, hemoglobina glicada, avaliação dos pés, medição recente de peso/altura e visitas domiciliares de ACS/TACS em janela de 36 meses.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 2 | `vl_hemoglobina_glicada` | `numeric(5,2)` | não |  | Valor do último resultado de hemoglobina glicada avaliado, em percentual (%), obtido de tb_fat_atd_ind_exames. |  | `oficial` |
| 3 | `dt_exame_hemoglobina_glicada` | `date` | não |  | Data do último exame de hemoglobina glicada consolidado a partir de MIP, MIAI e exames do atendimento individual. | SIGTAP 02.02.01.050-3 (0202010503) | `oficial` |
| 4 | `dt_solicitacao_hemoglobin_glcd` | `date` | não |  | Data da última solicitação do exame de hemoglobina glicada consolidada a partir de MIP, MIAI e exames do atendimento individual. | SIGTAP 02.02.01.050-3 (0202010503) | `oficial` |
| 5 | `dt_avaliacao_pes` | `date` | não |  | Data da última avaliação dos pés, identificada pelo grupo SIGTAP de avaliação dos pés. |  | `oficial` |
| 6 | `st_problema_ativo` | `integer` | não |  | Indica se diabetes consta como problema ativo na evolução mais recente de tb_fat_problema_condicao. | 0 - Não; 1 - Sim | `oficial` |
| 7 | `dt_ultima_consulta_diabetes` | `date` | não |  | Data da última consulta médica ou de enfermagem com CIAP2 ou CID10 do grupo de diabetes. |  | `oficial` |
| 8 | `nu_consultas_diabetes_36_meses` | `integer` | não |  | Quantidade de consultas com médico ou enfermeiro com CIAP2 ou CID10 de diabetes nos últimos 36 meses a partir do processamento. |  | `oficial` |
| 9 | `dt_penultima_visita_dom_diabts` | `date` | não |  | Data da visita domiciliar de ACS/TACS com motivo diabetes mais recente feita 30 ou mais dias antes da última, nos últimos 36 meses. | Regra 5.6.8: apenas CBO 515105 ou 322255; visitas intermediárias com intervalo < 30 dias entram apenas na contagem. | `oficial` |
| 10 | `dt_ultima_visita_dom_diabetes` | `date` | não |  | Data da última visita domiciliar de ACS/TACS com motivo diabetes nos últimos 36 meses. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 11 | `nu_visitas_dom_diabetes_36_mss` | `integer` | não |  | Quantidade de visitas domiciliares de ACS/TACS com motivo diabetes nos últimos 36 meses. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 12 | `dt_proxima_expiracao` | `date` | não |  | Data em que a consulta ou visita mais antiga sai da janela de 36 meses. Nula quando não há dados na janela. |  | `oficial` |
| 13 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |
| 14 | `dt_ultima_medicao_peso_altura` | `date` | não |  | Dia mais recente, nos últimos 12 meses a partir do processamento, com registro de peso e de altura no mesmo atendimento ou em atendimentos diferentes. | Adicionado na 5.6.8 (regra por dia). | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
