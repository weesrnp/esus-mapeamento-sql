# tb_mrt_saude_mulher

Tipo: tabela  
Grupo: data_marts  
Colunas: 15  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Acompanhamento corrente da saúde da mulher (st_saude_mulher = 1 em tb_mrt_condicoes_saude). Consolida exames de ISTs e rastreamento de câncer de colo de útero (incluindo HPV molecular) e de mama. Vacina HPV fica em tb_mrt_vacina. Não possui dt_proxima_expiracao.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 2 | `dt_ultima_consulta` | `date` | não |  | Data da última consulta médica ou de enfermagem com CIAP2 ou CID10 do grupo de saúde sexual e reprodutiva. |  | `oficial` |
| 3 | `dt_hiv` | `date` | não |  | Data mais recente entre exame avaliado e procedimento registrado do grupo HIV. |  | `oficial` |
| 4 | `dt_sifilis` | `date` | não |  | Data mais recente entre exame avaliado e procedimento registrado do grupo sífilis. |  | `oficial` |
| 5 | `dt_hepatite_b` | `date` | não |  | Data mais recente entre exame avaliado e procedimento registrado do grupo hepatite B. |  | `oficial` |
| 6 | `dt_hepatite_c` | `date` | não |  | Data mais recente entre exame avaliado e procedimento registrado do grupo hepatite C. |  | `oficial` |
| 7 | `dt_ult_solic_ca_colo_ut` | `date` | não |  | Data da última solicitação de exame de rastreamento de câncer de colo de útero (janela de 36 meses). Não inclui exame molecular de HPV. |  | `oficial` |
| 8 | `ds_proc_solic_colo_ut` | `character varying(500)` | não |  | Descrição do procedimento solicitado de câncer de colo de útero, obtida de tb_dim_procedimento.ds_proced. |  | `oficial` |
| 9 | `dt_ult_aval_ca_colo_ut` | `date` | não |  | Data da última avaliação de exame de rastreamento de câncer de colo de útero (janela de 36 meses). Não inclui exame molecular de HPV. |  | `oficial` |
| 10 | `ds_proc_aval_colo_ut` | `character varying(500)` | não |  | Descrição do procedimento avaliado de câncer de colo de útero, obtida de tb_dim_procedimento.ds_proced. |  | `oficial` |
| 11 | `dt_ult_solic_ca_mama` | `date` | não |  | Data da última solicitação de mamografia no rastreamento de câncer de mama. |  | `oficial` |
| 12 | `dt_ult_aval_ca_mama` | `date` | não |  | Data da última avaliação de resultado de mamografia no rastreamento de câncer de mama. |  | `oficial` |
| 13 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |
| 14 | `dt_ult_solic_hpv_colo_ut` | `date` | não |  | Data da última solicitação do exame molecular de detecção de HPV (janela de 60 meses no indicador C7). | Adicionado na 5.6.8; apenas SIGTAP 02.02.10.025-1 (0202100251). Não preenche dt_ult_solic_ca_colo_ut. | `oficial` |
| 15 | `dt_ult_aval_hpv_colo_ut` | `date` | não |  | Data da última avaliação do exame molecular de detecção de HPV (janela de 60 meses no indicador C7). | Adicionado na 5.6.8; apenas SIGTAP 02.02.10.025-1 (0202100251). Não preenche dt_ult_aval_ca_colo_ut. | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
