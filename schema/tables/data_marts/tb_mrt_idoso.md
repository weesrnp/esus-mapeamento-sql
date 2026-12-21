# tb_mrt_idoso

Tipo: tabela  
Grupo: data_marts  
Colunas: 24  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Acompanhamento corrente da pessoa idosa com 60 anos ou mais (st_idoso = 1 em tb_mrt_condicoes_saude). Consolida o último IVCF-20 e suas 13 dimensões, medições de peso/altura em 12 meses, visitas de ACS/TACS em 36 meses e última consulta. Vacina influenza fica em tb_mrt_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 2 | `st_ivcf` | `integer` | não |  | Indica se o cidadão possui registro de avaliação IVCF-20. | 0 - Não; 1 - Sim | `oficial` |
| 3 | `nu_ivcf_resultado` | `integer` | não |  | Pontuação total do último IVCF-20 aplicado ao cidadão. | 0 a 40 | `oficial` |
| 4 | `dt_ivcf_resultado` | `timestamp without time zone` | não |  | Data e hora do registro do último IVCF-20 aplicado. |  | `oficial` |
| 5 | `st_sg_idade` | `integer` | não |  | Indica se a dimensão 'Idade' do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 6 | `st_sg_percepcao_saude` | `integer` | não |  | Indica se a dimensão 'Percepção da saúde' do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 7 | `st_sg_avd_instrumental` | `integer` | não |  | Indica se a dimensão 'AVD Instrumental' do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 8 | `st_sg_avd_basica` | `integer` | não |  | Indica se a dimensão 'AVD Básica' do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 9 | `st_sg_cognicao` | `integer` | não |  | Indica se a dimensão 'Cognição' do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 10 | `st_sg_humor` | `integer` | não |  | Indica se a dimensão 'Humor' do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 11 | `st_sg_alcance_preensao_pinca` | `integer` | não |  | Indica se a dimensão 'Alcance, preensão e pinça' (grupo Mobilidade) do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 12 | `st_sg_cap_aerobica_muscular` | `integer` | não |  | Indica se a dimensão 'Capacidade aeróbica e/ou muscular' (grupo Mobilidade) do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 13 | `st_sg_marcha` | `integer` | não |  | Indica se a dimensão 'Marcha' (grupo Mobilidade) do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 14 | `st_sg_continencia` | `integer` | não |  | Indica se a dimensão 'Continência esfincteriana' (grupo Mobilidade) do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 15 | `st_sg_visao` | `integer` | não |  | Indica se a dimensão 'Visão' (grupo Comunicação) do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 16 | `st_sg_audicao` | `integer` | não |  | Indica se a dimensão 'Audição' (grupo Comunicação) do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 17 | `st_sg_comorbidade` | `integer` | não |  | Indica se a dimensão 'Comorbidade múltipla' do último IVCF-20 foi considerada alterada. |  | `oficial` |
| 18 | `nu_medicoes_peso_altura_12m` | `integer` | não |  | Quantidade de dias nos últimos 12 meses a partir do processamento com registro de peso e de altura, no mesmo atendimento ou em atendimentos diferentes. | Regra 5.6.8: contagem por dia. | `oficial` |
| 19 | `nu_visitas_dom_idoso_36_meses` | `integer` | não |  | Quantidade de visitas domiciliares de ACS/TACS nos últimos 36 meses, sem filtro de motivo. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 20 | `dt_penultima_visita_dom_idoso` | `date` | não |  | Data da visita domiciliar de ACS/TACS mais recente feita 30 ou mais dias antes da última, nos últimos 36 meses, sem filtro de motivo. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 21 | `dt_ultima_visita_dom_idoso` | `date` | não |  | Data da última visita domiciliar de ACS/TACS nos últimos 36 meses, sem filtro de motivo. | Regra 5.6.8: apenas CBO 515105 ou 322255. | `oficial` |
| 22 | `dt_proxima_expiracao` | `date` | não |  | Data em que o dado mais antigo sai da janela considerada. Nula quando não há dados na janela. |  | `oficial` |
| 23 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |
| 24 | `dt_ultima_consulta` | `date` | não |  | Data do último atendimento individual realizado por médico ou enfermeiro, sem filtro de CIAP2/CID10 e sem limite de período. | Adicionado na 5.6.8. | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
