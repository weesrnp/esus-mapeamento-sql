# tb_dim_equipe

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de equipes de saúde (identificadas por INE), amplamente referenciada nas tabelas fato e em tb_dim_vinculacao_equipes.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_equipe` | `bigint` | sim | PK | Chave primária sequencial da dimensão de equipe. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_ine` | `character varying(20)` | não |  | Identificador Nacional de Equipe (INE); tratar sempre como texto para preservar zeros à esquerda. |  | `campo` |
| 3 | `no_equipe` | `character varying(255)` | não |  | Nome da equipe de saúde. |  | `inferida` |
| 4 | `st_registro_valido` | `integer` | não |  | Indica se o registro foi validado no ETL noturno (entra como NULL na carga inicial e vira 1 após processamento; ignorar NULL e 0 em relatórios oficiais). | 0 = inválido; 1 = válido; NULL = carga em duas fases pendente | `campo` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |

Referenciada por: `tb_dim_vinculacao_equipes`, `tb_fat_app_atendimento`, `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atd_ind_exames`, `tb_fat_atd_ind_medicamentos`, `tb_fat_atd_ind_problemas`, `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_dom_prob_cond`, `tb_fat_atend_dom_proced`, `tb_fat_atend_odonto_encaminham`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_medicament`, `tb_fat_atend_odonto_problemas`, `tb_fat_atend_odonto_proced`, `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_atividade_coletiva`, `tb_fat_atvdd_coletiva_ext`, `tb_fat_atvdd_coletiva_int`, `tb_fat_atvdd_coletiva_part`, `tb_fat_atvdd_coletiva_propart`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_dom_familia`, `tb_fat_cad_domiciliar`, `tb_fat_cad_individual`, `tb_fat_cidadao`, `tb_fat_cidadao_pec`, `tb_fat_complementar`, `tb_fat_cuidado_compartilhado`, `tb_fat_familia`, `tb_fat_fichas`, `tb_fat_ivcf`, `tb_fat_marca_consumo_alimnt`, `tb_fat_problema_condicao`, `tb_fat_proced_atend`, `tb_fat_proced_atend_proced`, `tb_fat_procedimento`, `tb_fat_solicitacao_oci`, `tb_fat_vacinacao`, `tb_fat_vacinacao_vacina`, `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
