# tb_dim_cbo

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão da Classificação Brasileira de Ocupações (CBO), amplamente referenciada pelos fatos clínicos, odontológicos, visitas e procedimentos.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_cbo` | `bigint` | sim | PK | Chave primária sequencial da dimensão de CBO. | 1 = não informado (padrão das dimensões do DW) | `campo` |
| 2 | `nu_cbo` | `character varying(20)` | não |  | Código numérico CBO com até 6 dígitos (ex.: '515105' ACS, '322255' TACS, prefixos '2251'/'2252'/'2253'/'2231' médicos, '2235' enfermeiros, '2232'/'3224' saúde bucal). | Verificar vigência de portaria ao filtrar ocupações para indicadores | `campo` |
| 3 | `no_cbo` | `character varying(500)` | não |  | Nome/descrição da ocupação CBO. |  | `inferida` |
| 4 | `st_registro_valido` | `integer` | não |  | Indica se o registro é válido no DW (ignorar NULL e 0 em relatórios oficiais). | 0 = inválido/não cadastrado; 1 = válido; NULL = carga pendente de processamento | `campo` |
| 5 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |

Referenciada por: `tb_dim_grupo_cbo`, `tb_fat_app_atendimento`, `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atd_ind_exames`, `tb_fat_atd_ind_medicamentos`, `tb_fat_atd_ind_problemas`, `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_dom_prob_cond`, `tb_fat_atend_dom_proced`, `tb_fat_atend_odonto_encaminham`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_medicament`, `tb_fat_atend_odonto_problemas`, `tb_fat_atend_odonto_proced`, `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_atividade_coletiva`, `tb_fat_atvdd_coletiva_ext`, `tb_fat_atvdd_coletiva_int`, `tb_fat_atvdd_coletiva_part`, `tb_fat_atvdd_coletiva_propart`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_dom_familia`, `tb_fat_cad_domiciliar`, `tb_fat_cad_individual`, `tb_fat_complementar`, `tb_fat_cuidado_compartilhado`, `tb_fat_ivcf`, `tb_fat_marca_consumo_alimnt`, `tb_fat_problema_condicao`, `tb_fat_proced_atend`, `tb_fat_proced_atend_proced`, `tb_fat_procedimento`, `tb_fat_solicitacao_oci`, `tb_fat_vacinacao`, `tb_fat_vacinacao_vacina`, `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
