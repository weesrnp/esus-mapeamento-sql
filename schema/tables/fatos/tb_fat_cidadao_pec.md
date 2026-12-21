# tb_fat_cidadao_pec

Tipo: tabela  
Grupo: fatos  
Colunas: 15  
Fonte: `campo` (`nota_campo_pec_6.0.2`)

> Dimensão/fato central de identificação do cidadão no DW. Uma mesma pessoa pode ter mais de um registro (ex.: só CPF ou só CNS); use co_cidadao ou mapa por CPF/CNS e ignore st_deletar = 1.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_cidadao_pec` | `bigint` | sim | PK | Chave substituta sequencial do cidadão no DW. Pode ser recriada em reprocessamentos; prefira co_cidadao para ligar com tb_ods_cidadaos_vinculados. |  | `campo` |
| 2 | `co_cidadao` | `bigint` | não |  | Identificador civil mestre do cidadão (tb_cidadao.co_seq_cidadao). Pode ser nulo em registros vindos apenas com CPF/CNS; chave recomendada para ligar à ODS de vinculados na 6.0.2. |  | `campo` |
| 3 | `nu_cns` | `character varying(15)` | não |  | Cartão Nacional de Saúde (CNS) do cidadão. Usado como chave secundária de deduplicação quando não há CPF. |  | `campo` |
| 4 | `no_cidadao` | `character varying(500)` | não |  | Nome completo do cidadão. |  | `inferida` |
| 5 | `no_social_cidadao` | `character varying(500)` | não |  | Nome social informado pelo cidadão. |  | `inferida` |
| 6 | `co_dim_tempo_nascimento` | `bigint` | não |  | Data de nascimento do cidadão em formato inteiro YYYYMMDD. | YYYYMMDD; 30001231 = data não informada/sentinela | `campo` |
| 7 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Chave estrangeira para tb_dim_sexo.co_seq_dim_sexo. |  | `inferida` |
| 8 | `co_dim_identidade_genero` | `bigint` | não | FK → tb_dim_identidade_genero | Chave estrangeira para tb_dim_identidade_genero.co_seq_dim_identidade_genero. |  | `inferida` |
| 9 | `nu_telefone_celular` | `character varying(100)` | não |  | Número de telefone celular de contato do cidadão. |  | `inferida` |
| 10 | `st_faleceu` | `integer` | não |  | Indica se há registro de óbito para o cidadão. Use tb_fat_cidadao_pec.st_faleceu ou tb_cidadao.st_faleceu (tb_fat_cad_individual não possui essa coluna). | 0 = não; 1 = sim | `campo` |
| 11 | `st_lookup_etl` | `integer` | não |  | Indicador interno de controle de busca/resolução do cidadão pelo ETL. | 0/1 | `inferida` |
| 12 | `st_deletar` | `integer` | não |  | Marca registros substituídos ou descartados no reprocessamento do DW. Filtre st_deletar <> 1 ao resolver o cidadão por co_cidadao. | 0/NULL = ativo; 1 = marcado para exclusão/desconsiderar | `campo` |
| 13 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (somente dígitos). Chave principal recomendada para deduplicação de pessoa no DW. |  | `campo` |
| 14 | `co_dim_unidade_saude_vinc` | `bigint` | não | FK → tb_dim_unidade_saude | Unidade de saúde de vinculação do cidadão (tb_dim_unidade_saude.co_seq_dim_unidade_saude). |  | `inferida` |
| 15 | `co_dim_equipe_vinc` | `bigint` | não | FK → tb_dim_equipe | Equipe de vinculação do cidadão (tb_dim_equipe.co_seq_dim_equipe). |  | `inferida` |

Referenciada por: `tb_dim_cidadao_pec_grupo`, `tb_fat_app_atendimento`, `tb_fat_atd_ind_encaminhamentos`, `tb_fat_atd_ind_exames`, `tb_fat_atd_ind_medicamentos`, `tb_fat_atd_ind_problemas`, `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_odonto_encaminham`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_medicament`, `tb_fat_atend_odonto_problemas`, `tb_fat_atend_odonto_proced`, `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_atvdd_coletiva_part`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_dom_familia`, `tb_fat_cad_individual`, `tb_fat_complementar`, `tb_fat_consolidado_cidadao_fao`, `tb_fat_consolidado_cidadao_fp`, `tb_fat_cuidado_compartilhado`, `tb_fat_ivcf`, `tb_fat_marca_consumo_alimnt`, `tb_fat_op_acompanhamento_idosa`, `tb_fat_problema_condicao`, `tb_fat_proced_atend`, `tb_fat_proced_atend_proced`, `tb_fat_rel_op_gestante`, `tb_fat_solicitacao_oci`, `tb_fat_vacinacao`, `tb_fat_visita_domiciliar`, `tb_mrt_condicoes_saude`, `tb_mrt_desenv_infantil`, `tb_mrt_diabetes`, `tb_mrt_gestante_puerpera`, `tb_mrt_hipertensao`, `tb_mrt_idoso`, `tb_mrt_saude_bucal`, `tb_mrt_saude_mulher`, `tb_mrt_vacina`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
