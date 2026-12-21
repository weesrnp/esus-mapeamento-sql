# tb_dim_tempo

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Armazena datas estruturadas do calendário para ligação com as tabelas fato.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_tempo` | `bigint` | sim | PK | Chave da data armazenada como inteiro no formato YYYYMMDD (ex.: 20260825). Filtrar diretamente com BETWEEN, sem TO_DATE no WHERE. |  | `campo` |
| 2 | `dt_registro` | `date` | não |  | Data no formato AAAA-MM-DD (tipo date). |  | `oficial` |
| 3 | `nu_dia` | `integer` | não |  | Número do dia do mês. |  | `oficial` |
| 4 | `nu_mes` | `integer` | não |  | Número do mês. |  | `oficial` |
| 5 | `nu_ano` | `integer` | não |  | Número do ano. |  | `oficial` |
| 6 | `ds_dia_semana` | `character varying(100)` | não |  | Descrição do dia da semana. |  | `oficial` |

Referenciada por: `tb_dado_rel_processamento`, `tb_fat_app_atendimento`, `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atd_ind_exames`, `tb_fat_atd_ind_medicamentos`, `tb_fat_atd_ind_problemas`, `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_dom_prob_cond`, `tb_fat_atend_dom_proced`, `tb_fat_atend_odonto_encaminham`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_medicament`, `tb_fat_atend_odonto_problemas`, `tb_fat_atend_odonto_proced`, `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_atividade_coletiva`, `tb_fat_atvdd_coletiva_ext`, `tb_fat_atvdd_coletiva_int`, `tb_fat_atvdd_coletiva_part`, `tb_fat_atvdd_coletiva_propart`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_dom_familia`, `tb_fat_cad_domiciliar`, `tb_fat_cad_individual`, `tb_fat_cidadao`, `tb_fat_cidadao_aldeado`, `tb_fat_complementar`, `tb_fat_cuidado_compartilhado`, `tb_fat_familia`, `tb_fat_fichas`, `tb_fat_ivcf`, `tb_fat_marca_consumo_alimnt`, `tb_fat_problema_condicao`, `tb_fat_proced_atend`, `tb_fat_proced_atend_proced`, `tb_fat_procedimento`, `tb_fat_solicitacao_oci`, `tb_fat_vacinacao`, `tb_fat_vacinacao_vacina`, `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
