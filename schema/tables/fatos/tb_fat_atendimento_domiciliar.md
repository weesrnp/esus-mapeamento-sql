# tb_fat_atendimento_domiciliar

Tipo: tabela  
Grupo: fatos  
Colunas: 57  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_atendimento_domiciliar é populada sempre que os dados de um Atendimento Domiciliar são processados. Ela armazena o cabeçalho do atendimento e as condições avaliadas nas opções rápidas.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_atend_domiciliar` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 3 | `nu_atendimento` | `integer` | não |  | Número sequencial do atendimento no modelo de informação. |  | `oficial` |
| 4 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 5 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 6 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 7 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno do atendimento. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 8 | `co_dim_profissional_1` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 9 | `co_dim_cbo_1` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 10 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 11 | `co_dim_unidade_saude_1` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 12 | `co_dim_profissional_2` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional auxiliar. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 13 | `co_dim_cbo_2` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional auxiliar. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 14 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional auxiliar. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 15 | `co_dim_unidade_saude_2` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional auxiliar. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 16 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 17 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dataNascimento). |  | `oficial` |
| 18 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária do cidadão. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 19 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo do cidadão. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 20 | `co_dim_local_atendimento` | `bigint` | não | FK → tb_dim_local_atendimento | Código do local de atendimento. Campo co_seq_dim_local_atendimento da tb_dim_local_atendimento. |  | `oficial` |
| 21 | `co_dim_tipo_atendimento` | `bigint` | não | FK → tb_dim_tipo_atendimento | Código do tipo de atendimento. Campo co_seq_dim_tipo_atendimento da tb_dim_tipo_atendimento. |  | `oficial` |
| 22 | `co_dim_modalidade_ad` | `bigint` | não | FK → tb_dim_modalidade_ad | Código da modalidade de atenção domiciliar. Campo co_seq_dim_modalidade_ad da tb_dim_modalidade_ad. |  | `oficial` |
| 23 | `st_condic_acamado` | `integer` | não |  | Indica se o cidadão está acamado (LEDI: condicoesAvaliadas). |  | `oficial` |
| 24 | `st_condic_domiciliado` | `integer` | não |  | Indica se o cidadão está domiciliado (LEDI: condicoesAvaliadas). |  | `oficial` |
| 25 | `st_condic_ulceras_feridas` | `integer` | não |  | Indica presença de úlceras/feridas (LEDI: condicoesAvaliadas). |  | `oficial` |
| 26 | `st_condic_acompanham_nutricion` | `integer` | não |  | Indica acompanhamento nutricional (LEDI: condicoesAvaliadas). |  | `oficial` |
| 27 | `st_condic_uso_sonda_nasogastri` | `integer` | não |  | Indica uso de sonda nasogástrica (LEDI: condicoesAvaliadas). |  | `oficial` |
| 28 | `st_condic_uso_sonda_nasoentera` | `integer` | não |  | Indica uso de sonda nasoentérica (LEDI: condicoesAvaliadas). |  | `oficial` |
| 29 | `st_condic_uso_gastrostomia` | `integer` | não |  | Indica uso de gastrostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 30 | `st_condic_uso_colostomia` | `integer` | não |  | Indica uso de colostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 31 | `st_condic_uso_cistostomia` | `integer` | não |  | Indica uso de cistostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 32 | `st_condic_uso_sond_vesic_demor` | `integer` | não |  | Indica uso de sonda vesical de demora (LEDI: condicoesAvaliadas). |  | `oficial` |
| 33 | `st_condic_acomp_pre_operatorio` | `integer` | não |  | Indica acompanhamento pré-operatório (LEDI: condicoesAvaliadas). |  | `oficial` |
| 34 | `st_condic_acomp_pos_operatorio` | `integer` | não |  | Indica acompanhamento pós-operatório (LEDI: condicoesAvaliadas). |  | `oficial` |
| 35 | `st_condic_adapt_uso_ortes_prot` | `integer` | não |  | Indica adaptação ao uso de órteses/próteses (LEDI: condicoesAvaliadas). |  | `oficial` |
| 36 | `st_condic_reabilita_domiciliar` | `integer` | não |  | Indica reabilitação domiciliar (LEDI: condicoesAvaliadas). |  | `oficial` |
| 37 | `st_condic_cuidd_paliat_oncolog` | `integer` | não |  | Indica cuidados paliativos oncológicos (LEDI: condicoesAvaliadas). |  | `oficial` |
| 38 | `st_condic_cuidd_paliat_n_oncol` | `integer` | não |  | Indica cuidados paliativos não-oncológicos (LEDI: condicoesAvaliadas). |  | `oficial` |
| 39 | `st_condic_oxigenoterapia_domic` | `integer` | não |  | Indica uso de oxigenoterapia domiciliar (LEDI: condicoesAvaliadas). |  | `oficial` |
| 40 | `st_condic_uso_traqueostomia` | `integer` | não |  | Indica uso de traqueostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 41 | `st_condic_uso_aspir_via_aerea` | `integer` | não |  | Indica aspiração de via aérea (LEDI: condicoesAvaliadas). |  | `oficial` |
| 42 | `st_condic_suport_ventil_cpap` | `integer` | não |  | Indica suporte ventilatório com CPAP (LEDI: condicoesAvaliadas). |  | `oficial` |
| 43 | `st_condic_suport_ventil_bipap` | `integer` | não |  | Indica suporte ventilatório com BiPAP (LEDI: condicoesAvaliadas). |  | `oficial` |
| 44 | `st_condic_dialise_peritonial` | `integer` | não |  | Indica diálise peritoneal (LEDI: condicoesAvaliadas). |  | `oficial` |
| 45 | `st_condic_paracentese` | `integer` | não |  | Indica paracentese (LEDI: condicoesAvaliadas). |  | `oficial` |
| 46 | `st_condic_medicacao_parenteral` | `integer` | não |  | Indica uso de medicação parenteral (LEDI: condicoesAvaliadas). |  | `oficial` |
| 47 | `ds_filtro_cids` | `character varying(4000)` | não |  | Campo de filtro com os CIDs registrados no atendimento. |  | `oficial` |
| 48 | `ds_filtro_ciaps` | `character varying(4000)` | não |  | Campo de filtro com os CIAPs registrados no atendimento. |  | `oficial` |
| 49 | `ds_filtro_procedimentos` | `character varying(4000)` | não |  | Campo de filtro com os procedimentos registrados no atendimento. |  | `oficial` |
| 50 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha. |  | `oficial` |
| 51 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 52 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 53 | `co_dim_conduta_ad` | `bigint` | não | FK → tb_dim_conduta_ad | Código da conduta de atenção domiciliar. Campo co_seq_dim_conduta_ad da tb_dim_conduta_ad. |  | `oficial` |
| 54 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 55 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 56 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa para não informar CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 57 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF (LEDI: stCidadaoNaoPossuiCpf). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
