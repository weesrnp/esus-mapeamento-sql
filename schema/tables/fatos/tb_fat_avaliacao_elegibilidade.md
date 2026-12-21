# tb_fat_avaliacao_elegibilidade

Tipo: tabela  
Grupo: fatos  
Colunas: 92  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_avaliacao_elegibilidade é populada sempre que os dados de uma Avaliação de Elegibilidade são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_avaliacao_elegibldd` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_profissional_1` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 6 | `co_dim_cbo_1` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 7 | `co_dim_equipe_1` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 8 | `co_dim_unidade_saude_1` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 9 | `co_dim_profissional_2` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional auxiliar. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 10 | `co_dim_cbo_2` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional auxiliar. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 11 | `co_dim_equipe_2` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional auxiliar. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 12 | `co_dim_unidade_saude_2` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional auxiliar. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 13 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 14 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno da avaliação. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 15 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 16 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dataNascimentoCidadao). |  | `oficial` |
| 17 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária do cidadão. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 18 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo do cidadão. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 19 | `co_dim_procedencia_origem` | `bigint` | não | FK → tb_dim_procedencia_origem | Código da procedência/origem do cidadão. Campo co_seq_dim_procedencia_origem da tb_dim_procedencia_origem. |  | `oficial` |
| 20 | `st_condic_acamado` | `integer` | não |  | Indica se o cidadão está acamado (LEDI: condicoesAvaliadas). |  | `oficial` |
| 21 | `st_condic_domiciliado` | `integer` | não |  | Indica se o cidadão está domiciliado (LEDI: condicoesAvaliadas). |  | `oficial` |
| 22 | `st_condic_ulceras_feridas` | `integer` | não |  | Indica presença de úlceras/feridas (LEDI: condicoesAvaliadas). |  | `oficial` |
| 23 | `st_condic_acompanham_nutricion` | `integer` | não |  | Indica acompanhamento nutricional (LEDI: condicoesAvaliadas). |  | `oficial` |
| 24 | `st_condic_uso_sonda_nasogastri` | `integer` | não |  | Indica uso de sonda nasogástrica (LEDI: condicoesAvaliadas). |  | `oficial` |
| 25 | `st_condic_uso_sonda_nasoentera` | `integer` | não |  | Indica uso de sonda nasoentérica (LEDI: condicoesAvaliadas). |  | `oficial` |
| 26 | `st_condic_uso_gastrostomia` | `integer` | não |  | Indica uso de gastrostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 27 | `st_condic_uso_colostomia` | `integer` | não |  | Indica uso de colostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 28 | `st_condic_uso_cistostomia` | `integer` | não |  | Indica uso de cistostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 29 | `st_condic_uso_sond_vesic_demor` | `integer` | não |  | Indica uso de sonda vesical de demora (LEDI: condicoesAvaliadas). |  | `oficial` |
| 30 | `st_condic_acomp_pre_operatorio` | `integer` | não |  | Indica acompanhamento pré-operatório (LEDI: condicoesAvaliadas). |  | `oficial` |
| 31 | `st_condic_acomp_pos_operatorio` | `integer` | não |  | Indica acompanhamento pós-operatório (LEDI: condicoesAvaliadas). |  | `oficial` |
| 32 | `st_condic_adapt_uso_ortes_prot` | `integer` | não |  | Indica adaptação ao uso de órteses/próteses (LEDI: condicoesAvaliadas). |  | `oficial` |
| 33 | `st_condic_reabilita_domiciliar` | `integer` | não |  | Indica reabilitação domiciliar (LEDI: condicoesAvaliadas). |  | `oficial` |
| 34 | `st_condic_cuidd_paliat_oncolog` | `integer` | não |  | Indica cuidados paliativos oncológicos (LEDI: condicoesAvaliadas). |  | `oficial` |
| 35 | `st_condic_cuidd_paliat_n_oncol` | `integer` | não |  | Indica cuidados paliativos não-oncológicos (LEDI: condicoesAvaliadas). |  | `oficial` |
| 36 | `st_condic_oxigenoterapia_domic` | `integer` | não |  | Indica uso de oxigenoterapia domiciliar (LEDI: condicoesAvaliadas). |  | `oficial` |
| 37 | `st_condic_uso_traqueostomia` | `integer` | não |  | Indica uso de traqueostomia (LEDI: condicoesAvaliadas). |  | `oficial` |
| 38 | `st_condic_uso_aspir_via_aerea` | `integer` | não |  | Indica aspiração de via aérea (LEDI: condicoesAvaliadas). |  | `oficial` |
| 39 | `st_condic_suport_ventil_cpap` | `integer` | não |  | Indica suporte ventilatório com CPAP (LEDI: condicoesAvaliadas). |  | `oficial` |
| 40 | `st_condic_suport_ventil_bipap` | `integer` | não |  | Indica suporte ventilatório com BiPAP (LEDI: condicoesAvaliadas). |  | `oficial` |
| 41 | `st_condic_dialise_peritonial` | `integer` | não |  | Indica diálise peritoneal (LEDI: condicoesAvaliadas). |  | `oficial` |
| 42 | `st_condic_paracentese` | `integer` | não |  | Indica paracentese (LEDI: condicoesAvaliadas). |  | `oficial` |
| 43 | `st_condic_medicacao_parenteral` | `integer` | não |  | Indica uso de medicação parenteral (LEDI: condicoesAvaliadas). |  | `oficial` |
| 44 | `co_dim_cid_principal` | `bigint` | não | FK → tb_dim_cid | Código do CID10 principal. Campo co_seq_dim_cid10 da tb_dim_cid10. |  | `oficial` |
| 45 | `co_dim_cid_sec_1` | `bigint` | não | FK → tb_dim_cid | Código do CID10 secundário 1. Campo co_seq_dim_cid10 da tb_dim_cid10. |  | `oficial` |
| 46 | `co_dim_cid_sec_2` | `bigint` | não | FK → tb_dim_cid | Código do CID10 secundário 2. Campo co_seq_dim_cid10 da tb_dim_cid10. |  | `oficial` |
| 47 | `co_dim_conclusao_modalidade_ad` | `bigint` | não | FK → tb_dim_modalidade_ad | Código da conclusão de modalidade de atenção domiciliar. Campo co_seq_dim_conclusao_modalidade_ad da tb_dim_conclusao_modalidade_ad. |  | `oficial` |
| 48 | `co_dim_tipo_elegibilidade` | `bigint` | não | FK → tb_dim_tipo_elegibilidade | Código do tipo de elegibilidade. Campo co_seq_dim_tipo_elegibilidade da tb_dim_tipo_elegibilidade. |  | `oficial` |
| 49 | `st_inelegivel_instabil_clinica` | `integer` | não |  | Indica inelegibilidade por instabilidade clínica (LEDI: conclusaoDestinoInelegivel). |  | `oficial` |
| 50 | `st_inelegivel_necessid_propede` | `integer` | não |  | Indica inelegibilidade por necessidade de propedêutica (LEDI: conclusaoDestinoInelegivel). |  | `oficial` |
| 51 | `st_inelegivel_outro_motivo_cli` | `integer` | não |  | Indica inelegibilidade por outro motivo clínico (LEDI: conclusaoDestinoInelegivel). |  | `oficial` |
| 52 | `st_inelegivel_ausencia_cuidad` | `integer` | não |  | Indica inelegibilidade por ausência de cuidador (LEDI: conclusaoDestinoInelegivel). |  | `oficial` |
| 53 | `st_inelegivel_outra_condi_soci` | `integer` | não |  | Indica inelegibilidade por outra condição social (LEDI: conclusaoDestinoInelegivel). |  | `oficial` |
| 54 | `co_dim_raca_cor` | `bigint` | não | FK → tb_dim_raca_cor | Código da raça/cor do cidadão. Campo co_seq_dim_raca_cor da tb_dim_raca_cor. |  | `oficial` |
| 55 | `co_dim_etnia` | `bigint` | não | FK → tb_dim_etnia | Código da etnia do cidadão. Campo co_seq_dim_etnia da tb_dim_etnia. |  | `oficial` |
| 56 | `st_desconhece_nome_mae` | `integer` | não |  | Status que indica se o nome da mãe é desconhecido (LEDI: desconheceNomeMae). |  | `oficial` |
| 57 | `st_desconhece_nome_pai` | `integer` | não |  | Status que indica se o nome do pai é desconhecido (LEDI: desconheceNomePai). |  | `oficial` |
| 58 | `co_dim_nacionalidade` | `bigint` | não | FK → tb_dim_nacionalidade | Código da nacionalidade do cidadão. Campo co_seq_dim_nacionalidade da tb_dim_nacionalidade. |  | `oficial` |
| 59 | `dt_naturalizacao` | `date` | não |  | Data de naturalização do cidadão (LEDI: dtNaturalizacao). |  | `oficial` |
| 60 | `co_dim_pais_nascimento` | `bigint` | não | FK → tb_dim_pais | Código do país de nascimento do cidadão. Campo co_seq_dim_pais da tb_dim_pais. |  | `oficial` |
| 61 | `dt_entrada_brasil` | `date` | não |  | Data de entrada no Brasil (LEDI: dtEntradaBrasil). |  | `oficial` |
| 62 | `co_dim_municipio_cidadao` | `bigint` | não | FK → tb_dim_municipio | Código do município de nascimento/residência do cidadão. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 63 | `co_dim_tipo_logradouro` | `bigint` | não | FK → tb_dim_tipo_logradouro | Código do tipo de logradouro. Campo co_seq_dim_tipo_logradouro da tb_dim_tipo_logradouro. |  | `oficial` |
| 64 | `co_dim_municipio_residencia` | `bigint` | não | FK → tb_dim_municipio | Código do município de residência. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 65 | `nu_cns_cuidador` | `character(15)` | não |  | CNS do cuidador. |  | `oficial` |
| 66 | `co_dim_cuidador` | `bigint` | não | FK → tb_dim_cuidador | Código do tipo de cuidador. Campo co_seq_dim_cuidador da tb_dim_cuidador. |  | `oficial` |
| 67 | `no_nome` | `character varying(225)` | não |  | Nome do cidadão (LEDI: nomeCidadao). |  | `oficial` |
| 68 | `no_nome_social` | `character varying(225)` | não |  | Nome social do cidadão (LEDI: nomeSocialCidadao). |  | `oficial` |
| 69 | `nu_nis` | `character varying(32)` | não |  | NIS/PIS/PASEP do cidadão (LEDI: numeroNisPisPasep). |  | `oficial` |
| 70 | `no_nome_mae` | `character varying(225)` | não |  | Nome da mãe do cidadão (LEDI: nomeMaeCidadao). |  | `oficial` |
| 71 | `no_nome_pai` | `character varying(225)` | não |  | Nome do pai do cidadão (LEDI: nomePaiCidadao). |  | `oficial` |
| 72 | `nu_portaria_naturalizacao` | `character varying(65)` | não |  | Número da portaria de naturalização (LEDI: portariaNaturalizacao). |  | `oficial` |
| 73 | `co_dim_uf_cidadao` | `bigint` | não |  | Código da UF de nascimento do cidadão. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 74 | `no_email` | `character varying(225)` | não |  | Endereço de e-mail do cidadão (LEDI: emailCidadao). |  | `oficial` |
| 75 | `nu_cep_residencia` | `character varying(33)` | não |  | CEP do endereço de residência (LEDI: cep). |  | `oficial` |
| 76 | `co_dim_uf_residencia` | `bigint` | não |  | Código da UF de residência. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 77 | `no_bairro_residencia` | `character varying(545)` | não |  | Nome do bairro de residência. |  | `oficial` |
| 78 | `no_logradouro_residencia` | `character varying(161)` | não |  | Nome do logradouro de residência (LEDI: nomeLogradouro). |  | `oficial` |
| 79 | `nu_num_logradouro_residencia` | `character varying(33)` | não |  | Número do logradouro de residência (LEDI: numero). |  | `oficial` |
| 80 | `no_complemento_residencia` | `character varying(545)` | não |  | Complemento do endereço de residência (LEDI: complemento). |  | `oficial` |
| 81 | `no_referencia_residencia` | `character varying(200)` | não |  | Ponto de referência do endereço de residência (LEDI: pontoReferencia). |  | `oficial` |
| 82 | `nu_telefone_residencia` | `character varying(33)` | não |  | Telefone de residência do cidadão (LEDI: telefoneResidencia). |  | `oficial` |
| 83 | `nu_telefone_contato` | `character varying(33)` | não |  | Telefone de contato do cidadão (LEDI: telefoneContato). |  | `oficial` |
| 84 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 85 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 86 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 87 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 88 | `co_fat_cidadao_pec_cuidador` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec referente ao cuidador. |  | `oficial` |
| 89 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 90 | `nu_cpf_cuidador` | `character varying(11)` | não |  | CPF do cuidador. |  | `oficial` |
| 91 | `st_nao_possui_cpf` | `integer` | não |  | Indica se foi assinalado que o cidadão não possui CPF. |  | `inferida` |
| 92 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
