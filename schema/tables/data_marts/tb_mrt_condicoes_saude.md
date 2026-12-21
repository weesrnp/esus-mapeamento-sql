# tb_mrt_condicoes_saude

Tipo: tabela  
Grupo: data_marts  
Colunas: 29  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela base do Data Mart com um registro corrente por cidadão vinculado a alguma equipe. Concentra últimos atendimentos, medições recentes, último procedimento e práticas de cuidado (CVAT), vigência do Bolsa Família e marcadores de inclusão (st_*) nas demais tabelas temáticas.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 2 | `dt_ultimo_atend_medico` | `date` | não |  | Data do último atendimento individual realizado por profissional médico, classificado pelo CBO da lotação, sem filtro de CIAP2 ou CID10. |  | `oficial` |
| 3 | `dt_ultimo_atend_enfermagem` | `date` | não |  | Data do último atendimento individual realizado por profissional enfermeiro, classificado pelo CBO da lotação, sem filtro de CIAP2 ou CID10. |  | `oficial` |
| 4 | `dt_ultimo_atend_odonto` | `date` | não |  | Data do último atendimento odontológico individual realizado por cirurgião-dentista, classificado pelo CBO da lotação. |  | `oficial` |
| 5 | `dt_ultimo_atendimento` | `date` | não |  | Data do último atendimento, calculada como a maior data entre dt_ultimo_atend_medico, dt_ultimo_atend_enfermagem e dt_ultimo_atend_odonto. |  | `oficial` |
| 6 | `dt_ultima_visita` | `date` | não |  | Data da última visita domiciliar registrada para o cidadão, sem filtro de motivo. |  | `oficial` |
| 7 | `nu_ultimo_peso` | `character varying(10)` | não |  | Valor do último peso registrado para o cidadão, avaliado de forma independente da altura. |  | `oficial` |
| 8 | `dt_ultima_medicao_peso` | `date` | não |  | Data da última medição de peso registrada para o cidadão. |  | `oficial` |
| 9 | `nu_ultima_altura` | `character varying(10)` | não |  | Valor da última altura registrada para o cidadão, avaliada de forma independente do peso. |  | `oficial` |
| 10 | `dt_ultima_medicao_altura` | `date` | não |  | Data da última medição de altura registrada para o cidadão. |  | `oficial` |
| 11 | `nu_ultima_pressao_arterial` | `character varying(10)` | não |  | Valor da última pressão arterial registrada para o cidadão. |  | `oficial` |
| 12 | `dt_ultima_medicao_pa` | `date` | não |  | Data da última medição de pressão arterial registrada para o cidadão. |  | `oficial` |
| 13 | `st_diabetes` | `integer` | não |  | Marcador de inclusão na temática de diabetes (tb_mrt_diabetes): cidadão com avaliação de CIAP2 ou CID10 do grupo de diabetes em tb_fat_problema_condicao. | 0 - Não; 1 - Sim | `oficial` |
| 14 | `st_hipertensao` | `integer` | não |  | Marcador de inclusão na temática de hipertensão (tb_mrt_hipertensao): cidadão com avaliação de CIAP2 ou CID10 do grupo de hipertensão em tb_fat_problema_condicao. | 0 - Não; 1 - Sim | `oficial` |
| 15 | `st_idoso` | `integer` | não |  | Marcador de inclusão na temática da pessoa idosa (tb_mrt_idoso): cidadão com 60 anos de idade ou mais. | 0 - Não; 1 - Sim | `oficial` |
| 16 | `st_desenvolvimento_infantil` | `integer` | não |  | Marcador de inclusão na temática de desenvolvimento infantil (tb_mrt_desenv_infantil): cidadão de 0 a 4 anos (menos de 60 meses). | 0 - Não; 1 - Sim | `oficial` |
| 17 | `st_saude_bucal` | `integer` | não |  | Marcador de inclusão na temática de saúde bucal (tb_mrt_saude_bucal): cidadão com registro de alguma consulta odontológica individual. | 0 - Não; 1 - Sim | `oficial` |
| 18 | `st_saude_mulher` | `integer` | não |  | Marcador de inclusão na temática de saúde da mulher (tb_mrt_saude_mulher): 14 a 69 anos com sexo feminino (exceto identidade 'mulher transgênero'), sexo indeterminado ou sexo masculino com identidade 'homem transgênero'. | 0 - Não; 1 - Sim | `oficial` |
| 19 | `st_gestante_puerpera` | `integer` | não |  | Marcador de inclusão na temática de gestação e puerpério (tb_mrt_gestante_puerpera): cidadão com pré-natal ativo no módulo de atendimento do PEC. | 0 - Não; 1 - Sim | `oficial` |
| 20 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |
| 21 | `st_lookup_etl` | `integer` | não |  | Controle interno do ETL que indica se o registro precisa ser reprocessado. | 0 - Não; 1 - Sim | `oficial` |
| 22 | `ds_vigencia_bolsa_familia` | `character varying(6)` | não |  | Vigência do Bolsa Família obtida da importação de beneficiários. Preenchida apenas quando o cidadão é beneficiário. | Formato AAAA0S (ex.: 202401) | `oficial` |
| 23 | `dt_proxima_expiracao` | `date` | não |  | Menor data futura em que algum dado vence e as temáticas precisam ser reavaliadas, incluindo a próxima transição etária. Nula quando nenhum vencimento se aplica. |  | `oficial` |
| 24 | `dt_ultimo_procedimento` | `date` | não |  | Data do último procedimento ou vacinação fora de atendimento individual ou odontológico (regra CVAT). Desconsidera transcrição de caderneta, escuta inicial, registros excluídos/cancelados e datas futuras. | Adicionado na 5.6.8; nulo quando não há registro. | `oficial` |
| 25 | `tp_ultimo_procedimento` | `character varying(12)` | não |  | Tipo do último procedimento de dt_ultimo_procedimento (regra CVAT). Se houver ambos na mesma data, prevalece VACINACAO. | VACINACAO \| PROCEDIMENTO (nulo quando dt_ultimo_procedimento é nula) | `oficial` |
| 26 | `dt_ultima_pratica_cuidado` | `date` | não |  | Data da prática de cuidado mais recente (regra CVAT). Conta uma prática por tipo e por dia; desconsidera registros excluídos/cancelados e datas futuras. | Adicionado na 5.6.8; nulo quando não há registro. | `oficial` |
| 27 | `tp_ultima_pratica_cuidado` | `character varying(20)` | não |  | Tipo da prática de cuidado mais recente. Em caso de empate na mesma data, prevalece a ordem: ATEND_INDIVIDUAL, ATEND_ODONTOLOGICO, VISITA_DOMICILIAR, ATIVIDADE_COLETIVA, CONSUMO_ALIMENTAR. | ATEND_INDIVIDUAL \| ATEND_ODONTOLOGICO \| VISITA_DOMICILIAR (desfecho 'Visita realizada') \| ATIVIDADE_COLETIVA (participante identificado) \| CONSUMO_ALIMENTAR (apenas em dia sem outra prática) | `oficial` |
| 28 | `dt_penultima_pratica_cuidado` | `date` | não |  | Data da prática de cuidado anterior à de dt_ultima_pratica_cuidado, podendo ser do mesmo dia. Nula quando há menos de duas práticas. | Adicionado na 5.6.8 | `oficial` |
| 29 | `tp_penultima_pratica_cuidado` | `character varying(20)` | não |  | Tipo da prática de cuidado referente a dt_penultima_pratica_cuidado. Nula quando dt_penultima_pratica_cuidado é nula. | Mesmos valores de tp_ultima_pratica_cuidado | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
