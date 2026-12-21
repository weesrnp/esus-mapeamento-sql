# tb_mrt_desenv_infantil

Tipo: tabela  
Grupo: data_marts  
Colunas: 21  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Acompanhamento corrente do desenvolvimento infantil para crianças com menos de 60 meses (st_desenvolvimento_infantil = 1 em tb_mrt_condicoes_saude). Consolida consultas, medições de peso/altura, visitas domiciliares de ACS/TACS e suplementação de Vitamina A. Vacinas ficam em tb_mrt_vacina.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 3 | `nu_idade_primeira_conslt_anos` | `integer` | não |  | Componente anos da idade na data da primeira consulta médica ou de enfermagem (qualquer tipo) realizada até os 24 meses. |  | `oficial` |
| 4 | `nu_idade_primeira_conslt_meses` | `integer` | não |  | Componente meses da idade na data da primeira consulta médica ou de enfermagem (qualquer tipo) realizada até os 24 meses. |  | `oficial` |
| 5 | `nu_idade_primeira_conslt_dias` | `integer` | não |  | Componente dias da idade na data da primeira consulta médica ou de enfermagem (qualquer tipo) realizada até os 24 meses. |  | `oficial` |
| 6 | `nu_consultas_ate_24m` | `integer` | não |  | Quantidade de consultas com médico ou enfermeiro realizadas até os 24 meses de idade. |  | `oficial` |
| 7 | `nu_medicoes_peso_altura_24m` | `integer` | não |  | Quantidade de dias antes dos 24 meses de idade com registro de peso e de altura, no mesmo atendimento ou em atendimentos diferentes no mesmo dia. | Regra 5.6.8: contagem por dia (dois atendimentos com peso e altura no mesmo dia contam como 1). | `oficial` |
| 8 | `nu_visitas_dom_24m` | `integer` | não |  | Quantidade de visitas domiciliares de ACS ou TACS com motivo criança ou recém-nascido até os 24 meses de idade. | Regra 5.6.8: apenas CBO 515105 (ACS) ou 322255 (TACS). | `oficial` |
| 11 | `dt_ultima_suplementacao_vit_a` | `date` | não |  | Data da última aplicação de suplementação de Vitamina A. | SIGTAP 01.01.04.005-9 (0101040059) | `oficial` |
| 12 | `nu_idade_ult_supl_vit_a_anos` | `integer` | não |  | Componente anos da idade na data da última suplementação de Vitamina A. |  | `oficial` |
| 13 | `nu_idade_ult_supl_vit_a_meses` | `integer` | não |  | Componente meses da idade na data da última suplementação de Vitamina A. |  | `oficial` |
| 14 | `nu_idade_ult_supl_vit_a_dias` | `integer` | não |  | Componente dias da idade na data da última suplementação de Vitamina A. |  | `oficial` |
| 15 | `nu_doses_vit_a_6a11m` | `integer` | não |  | Quantidade de doses de Vitamina A administradas entre 6 e 11 meses de idade. | SIGTAP 01.01.04.005-9 (0101040059) | `oficial` |
| 16 | `nu_doses_vit_a_12a23m` | `integer` | não |  | Quantidade de doses de Vitamina A administradas entre 12 e 23 meses de idade. | SIGTAP 01.01.04.005-9 (0101040059) | `oficial` |
| 17 | `nu_doses_vit_a_24a59m` | `integer` | não |  | Quantidade de doses de Vitamina A administradas entre 24 e 59 meses de idade. | SIGTAP 01.01.04.005-9 (0101040059) | `oficial` |
| 18 | `dt_proxima_expiracao` | `date` | não |  | Data em que o dado mais antigo sai da janela considerada. Nula quando não há dados na janela. |  | `oficial` |
| 19 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |
| 20 | `dt_30_dias_vida` | `date` | não |  | Data em que a criança completa 30 dias de vida (nascimento + 30 dias). Prazo da primeira consulta e da primeira visita domiciliar (indicador C2). | Adicionado na 5.6.8 | `oficial` |
| 21 | `dt_6_meses_vida` | `date` | não |  | Data em que a criança completa 6 meses de vida (nascimento + 6 meses). Prazo da segunda visita domiciliar (indicador C2). | Adicionado na 5.6.8 | `oficial` |
| 22 | `dt_primeira_conslt_presencial` | `date` | não |  | Data da primeira consulta presencial de médico ou enfermeiro. Desconsidera chamadas de vídeo e consultas sem participação do cidadão. | Adicionado na 5.6.8; substitui dt_primeira_consulta. | `oficial` |
| 23 | `dt_primeira_visita_acs_tacs` | `date` | não |  | Data da primeira visita domiciliar de ACS ou TACS com motivo criança ou recém-nascido. | Adicionado na 5.6.8; substitui dt_primeira_visita. Apenas CBO 515105 ou 322255. | `oficial` |
| 24 | `dt_segunda_visita_acs_tacs` | `date` | não |  | Data da segunda visita domiciliar de ACS ou TACS com motivo criança ou recém-nascido. | Adicionado na 5.6.8; substitui dt_segunda_visita. Apenas CBO 515105 ou 322255. | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
