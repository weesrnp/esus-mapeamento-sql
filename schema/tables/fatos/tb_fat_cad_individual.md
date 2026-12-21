# tb_fat_cad_individual

Tipo: tabela  
Grupo: fatos  
Colunas: 152  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_cad_individual é populada sempre que os dados de um Cadastro Individual do Cidadão são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_cad_individual` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuid). |  | `oficial` |
| 3 | `nu_uuid_ficha_origem` | `character varying(96)` | não |  | Identificador universalmente único do modelo de informação de origem do cadastro (LEDI: uuidFichaOriginadora). |  | `oficial` |
| 4 | `st_recusa_cadastro` | `integer` | não |  | Status que indica se o cidadão recusou o cadastro (LEDI: statusTermoRecusaCadastroIndividualAtencaoBasica). |  | `oficial` |
| 5 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 6 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dataNascimentoCidadao). |  | `oficial` |
| 7 | `st_desconhece_mae` | `integer` | não |  | Status que indica se não há identificação da mãe do cidadão (LEDI: desconheceNomeMae). |  | `oficial` |
| 8 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 9 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 10 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 11 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 12 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 13 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 14 | `co_dim_tempo_validade` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar a data de validade do cadastro. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 15 | `co_dim_tempo_validade_recusa` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar a data de validade da recusa de cadastro. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 16 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo do cidadão. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 17 | `co_dim_raca_cor` | `bigint` | não | FK → tb_dim_raca_cor | Código da raça/cor do cidadão. Campo co_seq_dim_raca_cor da tb_dim_raca_cor. |  | `oficial` |
| 18 | `co_dim_nacionalidade` | `bigint` | não | FK → tb_dim_nacionalidade | Código da nacionalidade do cidadão. Campo co_seq_dim_nacionalidade da tb_dim_nacionalidade. |  | `oficial` |
| 19 | `co_dim_pais_nascimento` | `bigint` | não | FK → tb_dim_pais | Código do país de nascimento do cidadão. Campo co_seq_dim_pais da tb_dim_pais. |  | `oficial` |
| 20 | `co_dim_municipio_cidadao` | `bigint` | não | FK → tb_dim_municipio | Código do município de nascimento do cidadão. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 21 | `nu_cns_responsavel` | `character(15)` | não |  | CNS do responsável familiar (LEDI: cnsResponsavelFamiliar). |  | `oficial` |
| 22 | `st_responsavel_familiar` | `integer` | não |  | Status que indica se o cidadão é o responsável familiar (LEDI: statusEhResponsavel). |  | `oficial` |
| 23 | `st_frequenta_creche` | `integer` | não |  | Status que indica se a criança frequenta creche (LEDI: statusFrequentaEscola). |  | `oficial` |
| 24 | `st_frequenta_cuidador` | `integer` | não |  | Status que indica se a criança fica com cuidador (LEDI: statusFrequentaBenzedeira). |  | `oficial` |
| 25 | `st_participa_grupo_comunitario` | `integer` | não |  | Status que indica se o cidadão participa de algum grupo comunitário (LEDI: statusParticipaGrupoComunitario). |  | `oficial` |
| 26 | `st_plano_saude_privado` | `integer` | não |  | Status que indica se o cidadão possui plano de saúde privado (LEDI: statusPossuiPlanoSaudePrivado). |  | `oficial` |
| 27 | `st_comunidade_tradicional` | `integer` | não |  | Status que indica se o cidadão é membro de comunidade tradicional (LEDI: statusMembroPovoComunidadeTradicional). |  | `oficial` |
| 28 | `st_deficiencia` | `integer` | não |  | Status que indica se o cidadão tem alguma deficiência (LEDI: statusTemAlgumaDeficiencia). |  | `oficial` |
| 29 | `st_defi_auditiva` | `integer` | não |  | Indica o(s) tipo(s) de deficiência do cidadão (LEDI: deficienciasCidadao). |  | `oficial` |
| 30 | `st_defi_intelectual_cognitiva` | `integer` | não |  | Indica o(s) tipo(s) de deficiência do cidadão (LEDI: deficienciasCidadao). |  | `oficial` |
| 31 | `st_defi_outra` | `integer` | não |  | Indica o(s) tipo(s) de deficiência do cidadão (LEDI: deficienciasCidadao). |  | `oficial` |
| 32 | `st_defi_visual` | `integer` | não |  | Indica o(s) tipo(s) de deficiência do cidadão (LEDI: deficienciasCidadao). |  | `oficial` |
| 33 | `st_defi_fisica` | `integer` | não |  | Indica o(s) tipo(s) de deficiência do cidadão (LEDI: deficienciasCidadao). |  | `oficial` |
| 34 | `st_gestante` | `integer` | não |  | Status que indica se a cidadã está gestante (LEDI: statusEhGestante). |  | `oficial` |
| 35 | `st_doenca_respiratoria` | `integer` | não |  | Status que indica se o cidadão tem doença respiratória (LEDI: statusTemDoencaRespiratoria). |  | `oficial` |
| 36 | `st_doenca_respira_asma` | `integer` | não |  | Indica o(s) tipo(s) de doença respiratória do cidadão (LEDI: doencaRespiratoria). |  | `oficial` |
| 37 | `st_doenca_respira_dpoc_enfisem` | `integer` | não |  | Indica o(s) tipo(s) de doença respiratória do cidadão (LEDI: doencaRespiratoria). |  | `oficial` |
| 38 | `st_doenca_respira_outra` | `integer` | não |  | Indica o(s) tipo(s) de doença respiratória do cidadão (LEDI: doencaRespiratoria). |  | `oficial` |
| 39 | `st_doenca_respira_n_sabe` | `integer` | não |  | Indica o(s) tipo(s) de doença respiratória do cidadão (LEDI: doencaRespiratoria). |  | `oficial` |
| 40 | `st_fumante` | `integer` | não |  | Status que indica se o cidadão é fumante (LEDI: statusEhFumante). |  | `oficial` |
| 41 | `st_alcool` | `integer` | não |  | Status que indica se o cidadão usa álcool (LEDI: statusEhDependenteAlcool). |  | `oficial` |
| 42 | `st_outra_droga` | `integer` | não |  | Status que indica se o cidadão usa outras drogas (LEDI: statusEhDependenteOutrasDrogas). |  | `oficial` |
| 43 | `st_hipertensao_arterial` | `integer` | não |  | Status que indica se o cidadão tem hipertensão arterial (LEDI: statusTemHipertensaoArterial). |  | `oficial` |
| 44 | `st_diabete` | `integer` | não |  | Status que indica se o cidadão tem diabetes (LEDI: statusTemDiabetes). |  | `oficial` |
| 45 | `st_avc` | `integer` | não |  | Status que indica se o cidadão já teve AVC/derrame (LEDI: statusTeveAvcDerrame). |  | `oficial` |
| 46 | `st_infarto` | `integer` | não |  | Status que indica se o cidadão já teve infarto (LEDI: statusTeveInfarto). |  | `oficial` |
| 47 | `st_hanseniase` | `integer` | não |  | Status que indica se o cidadão tem hanseníase (LEDI: statusTemHanseniase). |  | `oficial` |
| 48 | `st_tuberculose` | `integer` | não |  | Status que indica se o cidadão tem tuberculose (LEDI: statusTemTuberculose). |  | `oficial` |
| 49 | `st_cancer` | `integer` | não |  | Status que indica se o cidadão tem câncer (LEDI: statusTemTeveCancer). |  | `oficial` |
| 50 | `st_internacao_12` | `integer` | não |  | Status que indica se o cidadão esteve internado nos últimos 12 meses (LEDI: statusTeveInternadoem12Meses). |  | `oficial` |
| 51 | `st_tratamento_psiquiatra` | `integer` | não |  | Status que indica se o cidadão está em tratamento psiquiátrico (LEDI: statusDiagnosticoMental). |  | `oficial` |
| 52 | `st_acamado` | `integer` | não |  | Status que indica se o cidadão está acamado (LEDI: statusEstaAcamado). |  | `oficial` |
| 53 | `st_domiciliado` | `integer` | não |  | Status que indica se o cidadão está domiciliado (LEDI: statusEstaDomiciliado). |  | `oficial` |
| 54 | `st_usa_planta_medicinal` | `integer` | não |  | Status que indica se o cidadão usa plantas medicinais (LEDI: statusUsaPlantasMedicinais). |  | `oficial` |
| 55 | `st_doenca_cardiaca` | `integer` | não |  | Status que indica se o cidadão tem doença cardíaca (LEDI: statusTeveDoencaCardiaca). |  | `oficial` |
| 56 | `st_doenca_card_insuficiencia` | `integer` | não |  | Indica o(s) tipo(s) de doença cardíaca do cidadão (LEDI: doencaCardiaca). |  | `oficial` |
| 57 | `st_doenca_card_outro` | `integer` | não |  | Indica o(s) tipo(s) de doença cardíaca do cidadão (LEDI: doencaCardiaca). |  | `oficial` |
| 58 | `st_doenca_card_n_sabe` | `integer` | não |  | Indica o(s) tipo(s) de doença cardíaca do cidadão (LEDI: doencaCardiaca). |  | `oficial` |
| 59 | `st_problema_rins` | `integer` | não |  | Status que indica se o cidadão tem problema nos rins (LEDI: statusTemTeveDoencasRins). |  | `oficial` |
| 60 | `st_problema_rins_insuficiencia` | `integer` | não |  | Indica o(s) tipo(s) de problema renal do cidadão (LEDI: doencaRins). |  | `oficial` |
| 61 | `st_problema_rins_outro` | `integer` | não |  | Indica o(s) tipo(s) de problema renal do cidadão (LEDI: doencaRins). |  | `oficial` |
| 62 | `st_problema_rins_nao_sabe` | `integer` | não |  | Indica o(s) tipo(s) de problema renal do cidadão (LEDI: doencaRins). |  | `oficial` |
| 63 | `st_pic` | `integer` | não |  | Status que indica se o cidadão usa práticas integrativas e complementares em saúde (PIC) (LEDI: statusUsaOutrasPraticasIntegrativasOuComplementares). |  | `oficial` |
| 64 | `st_morador_rua` | `integer` | não |  | Status que indica se o cidadão é morador de rua (LEDI: statusSituacaoRua). |  | `oficial` |
| 65 | `st_recebe_beneficio` | `integer` | não |  | Status que indica se o cidadão recebe algum benefício social (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 66 | `st_referencia_familiar` | `integer` | não |  | Status que indica se o cidadão é a referência da família no território (LEDI: statusPossuiReferenciaFamiliar). |  | `oficial` |
| 67 | `co_dim_frequencia_alimentacao` | `bigint` | não | FK → tb_dim_frequencia_alimentacao | Código da frequência de alimentação. Campo co_seq_dim_frequencia_alimentacao da tb_dim_frequencia_alimentacao. |  | `oficial` |
| 68 | `st_orig_alimen_restaurante_pop` | `integer` | não |  | Indica a(s) origem(ns) da alimentação do cidadão em situação de rua (LEDI: origemAlimentoSituacaoRua). |  | `oficial` |
| 69 | `st_orig_alimen_doacao_reli` | `integer` | não |  | Indica a(s) origem(ns) da alimentação do cidadão em situação de rua (LEDI: origemAlimentoSituacaoRua). |  | `oficial` |
| 70 | `st_orig_alimen_doacao_rest` | `integer` | não |  | Indica a(s) origem(ns) da alimentação do cidadão em situação de rua (LEDI: origemAlimentoSituacaoRua). |  | `oficial` |
| 71 | `st_orig_alimen_doacao_popular` | `integer` | não |  | Indica a(s) origem(ns) da alimentação do cidadão em situação de rua (LEDI: origemAlimentoSituacaoRua). |  | `oficial` |
| 72 | `st_orig_alimen_outros` | `integer` | não |  | Indica a(s) origem(ns) da alimentação do cidadão em situação de rua (LEDI: origemAlimentoSituacaoRua). |  | `oficial` |
| 73 | `st_acompanhado_instituicao` | `integer` | não |  | Status que indica se o cidadão é acompanhado por alguma instituição (LEDI: statusAcompanhadoPorOutraInstituicao). |  | `oficial` |
| 74 | `st_visita_familiar_frequente` | `integer` | não |  | Status que indica se o cidadão visita a família com frequência (LEDI: statusVisitaFamiliarFrequentemente). |  | `oficial` |
| 75 | `st_higiene_pessoal_acesso` | `integer` | não |  | Status que indica se o cidadão em situação de rua tem acesso a higiene pessoal (LEDI: statusTemAcessoHigienePessoalSituacaoRua). |  | `oficial` |
| 76 | `st_hig_pess_banho` | `integer` | não |  | Indica o(s) tipo(s) de acesso a higiene pessoal (LEDI: higienePessoalSituacaoRua). |  | `oficial` |
| 77 | `st_hig_pess_sanitario` | `integer` | não |  | Indica o(s) tipo(s) de acesso a higiene pessoal (LEDI: higienePessoalSituacaoRua). |  | `oficial` |
| 78 | `st_hig_pess_higiene_bucal` | `integer` | não |  | Indica o(s) tipo(s) de acesso a higiene pessoal (LEDI: higienePessoalSituacaoRua). |  | `oficial` |
| 79 | `st_hig_pess_outros` | `integer` | não |  | Indica o(s) tipo(s) de acesso a higiene pessoal (LEDI: higienePessoalSituacaoRua). |  | `oficial` |
| 80 | `co_dim_tipo_parentesco` | `bigint` | não | FK → tb_dim_tipo_parentesco | Código do tipo de parentesco com o responsável familiar. Campo co_seq_dim_tipo_parentesco da tb_dim_tipo_parentesco. |  | `oficial` |
| 81 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código do CBO do profissional que realizou o cadastro. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 82 | `co_dim_tipo_escolaridade` | `bigint` | não | FK → tb_dim_tipo_escolaridade | Código do grau de escolaridade do cidadão. Campo co_seq_dim_tipo_escolaridade da tb_dim_tipo_escolaridade. |  | `oficial` |
| 83 | `co_dim_situacao_trabalho` | `bigint` | não | FK → tb_dim_situacao_trabalho | Código da situação de trabalho do cidadão. Campo co_seq_dim_situacao_trabalho da tb_dim_situacao_trabalho. |  | `oficial` |
| 84 | `co_dim_tipo_orientacao_sexual` | `bigint` | não | FK → tb_dim_tipo_orientacao_sexual | Código da orientação sexual do cidadão. Campo co_seq_dim_tipo_orientacao_sexual da tb_dim_tipo_orientacao_sexual. |  | `oficial` |
| 85 | `co_dim_tipo_saida_cadastro` | `bigint` | não | FK → tb_dim_tipo_saida_cadastro | Código do tipo de saída do cadastro. Campo co_seq_dim_tipo_saida_cadastro da tb_dim_tipo_saida_cadastro. |  | `oficial` |
| 86 | `co_dim_tipo_condicao_peso` | `bigint` | não | FK → tb_dim_tipo_condicao_peso | Código da condição de peso do cidadão. Campo co_seq_dim_tipo_condicao_peso da tb_dim_tipo_condicao_peso. |  | `oficial` |
| 87 | `co_dim_tempo_morador_rua` | `bigint` | não | FK → tb_dim_tempo_morador_rua | Código do tempo em situação de rua. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 88 | `co_dim_etnia` | `bigint` | não | FK → tb_dim_etnia | Código da etnia do cidadão. Campo co_seq_dim_etnia da tb_dim_etnia. |  | `oficial` |
| 89 | `co_dim_cbo_cidadao` | `bigint` | não | FK → tb_dim_cbo | Código do CBO (ocupação) do cidadão. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 90 | `co_dim_identidade_genero` | `bigint` | não | FK → tb_dim_identidade_genero | Código da identidade de gênero do cidadão. Campo co_seq_dim_identidade_genero da tb_dim_identidade_genero. |  | `oficial` |
| 91 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária do cidadão. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 92 | `st_desconhece_pai` | `integer` | não |  | Status que indica se não há identificação do pai do cidadão (LEDI: desconheceNomePai). |  | `oficial` |
| 93 | `st_informar_orientacao_sexual` | `integer` | não |  | Status que indica se o cidadão optou por não informar a orientação sexual (LEDI: statusDesejaInformarOrientacaoSexual). |  | `oficial` |
| 94 | `st_informar_identidade_genero` | `integer` | não |  | Status que indica se o cidadão optou por não informar a identidade de gênero (LEDI: statusDesejaInformarIdentidadeGenero). |  | `oficial` |
| 95 | `dt_naturalizacao` | `date` | não |  | Data de naturalização do cidadão (LEDI: dtNaturalizacao). |  | `oficial` |
| 96 | `dt_entrada_brasil` | `date` | não |  | Data de entrada no Brasil (LEDI: dtEntradaBrasil). |  | `oficial` |
| 97 | `dt_obito` | `date` | não |  | Data do óbito do cidadão (LEDI: dataObito). |  | `oficial` |
| 98 | `st_respons_crianca_adulto_resp` | `integer` | não |  | Indica com quem fica a criança de 0 a 9 anos (LEDI: responsavelPorCrianca). |  | `oficial` |
| 99 | `st_respons_crianca_outra_crian` | `integer` | não |  | Indica com quem fica a criança de 0 a 9 anos (LEDI: responsavelPorCrianca). |  | `oficial` |
| 100 | `st_respons_crianca_adolescente` | `integer` | não |  | Indica com quem fica a criança de 0 a 9 anos (LEDI: responsavelPorCrianca). |  | `oficial` |
| 101 | `st_respons_crianca_sozinha` | `integer` | não |  | Indica com quem fica a criança de 0 a 9 anos (LEDI: responsavelPorCrianca). |  | `oficial` |
| 102 | `st_respons_crianca_creche` | `integer` | não |  | Indica com quem fica a criança de 0 a 9 anos (LEDI: responsavelPorCrianca). |  | `oficial` |
| 103 | `st_respons_crianca_outro` | `integer` | não |  | Indica com quem fica a criança de 0 a 9 anos (LEDI: responsavelPorCrianca). |  | `oficial` |
| 104 | `nu_micro_area` | `character varying(3)` | não |  | Número da microárea onde o cidadão reside (LEDI: microarea). |  | `oficial` |
| 105 | `st_processo_linha_tempo` | `integer` | não |  | Indica o processamento do cadastro na linha do tempo do cidadão. |  | `oficial` |
| 106 | `st_processo_cidadao` | `integer` | não |  | Indica o processamento do cadastro no contexto do processo do cidadão. |  | `oficial` |
| 107 | `no_nome` | `character varying(500)` | não |  | Nome do cidadão (LEDI: nomeCidadao). |  | `oficial` |
| 108 | `no_nome_social` | `character varying(500)` | não |  | Nome social do cidadão (LEDI: nomeSocial). |  | `oficial` |
| 109 | `no_nome_mae` | `character varying(500)` | não |  | Nome da mãe do cidadão (LEDI: nomeMaeCidadao). |  | `oficial` |
| 110 | `no_nome_pai` | `character varying(500)` | não |  | Nome do pai do cidadão (LEDI: nomePaiCidadao). |  | `oficial` |
| 111 | `nu_nis` | `character varying(32)` | não |  | NIS/PIS/PASEP do cidadão (LEDI: numeroNisPisPasep). |  | `oficial` |
| 112 | `nu_portaria_naturalizacao` | `character varying(65)` | não |  | Número da portaria de naturalização (LEDI: portariaNaturalizacao). |  | `oficial` |
| 113 | `nu_celular` | `character varying(33)` | não |  | Número de celular do cidadão (LEDI: telefoneCelular). |  | `oficial` |
| 114 | `no_email` | `character varying(500)` | não |  | Endereço de e-mail do cidadão (LEDI: emailCidadao). |  | `oficial` |
| 115 | `nu_obito_do` | `character varying(32)` | não |  | Número da Declaração de Óbito do cidadão (LEDI: numeroDO). |  | `oficial` |
| 116 | `no_maternidade_referencia` | `character varying(500)` | não |  | Nome da maternidade de referência (LEDI: maternidadeDeReferencia). |  | `oficial` |
| 117 | `no_causa_internacao12` | `character varying(500)` | não |  | Descrição da causa de internação nos últimos 12 meses (LEDI: descricaoCausaInternacaoEm12Meses). |  | `oficial` |
| 118 | `no_plantas_medicinais` | `character varying(500)` | não |  | Descrição das plantas medicinais utilizadas (LEDI: descricaoPlantasMedicinaisUsadas). |  | `oficial` |
| 119 | `no_outra_condicao1` | `character varying(500)` | não |  | Descrição de outra condição de saúde 1 (LEDI: descricaoOutraCondicao1). |  | `oficial` |
| 120 | `no_outra_condicao2` | `character varying(500)` | não |  | Descrição de outra condição de saúde 2 (LEDI: descricaoOutraCondicao2). |  | `oficial` |
| 121 | `no_outra_condicao3` | `character varying(500)` | não |  | Descrição de outra condição de saúde 3 (LEDI: descricaoOutraCondicao3). |  | `oficial` |
| 122 | `no_acompanhado_instituicao` | `character varying(500)` | não |  | Nome da instituição que acompanha o cidadão (LEDI: outraInstituicaoQueAcompanha). |  | `oficial` |
| 123 | `no_visita_familiar_parentesco` | `character varying(500)` | não |  | Grau de parentesco do familiar visitado frequentemente (LEDI: grauParentescoFamiliarFrequentado). |  | `oficial` |
| 124 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 125 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 126 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 127 | `st_gerado_automaticamente` | `integer` | não |  | Indica se o registro foi gerado automaticamente pelo sistema. |  | `oficial` |
| 128 | `st_ficha_inativa` | `integer` | não |  | Indica se a ficha de cadastro individual está inativa. Em consultas de histórico, escolha primeiro a ficha mais recente por cidadão e só depois descarte st_ficha_inativa = 1. | 0 = ativa; 1 = inativa | `campo` |
| 129 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 130 | `co_fat_cidadao_pec_responsvl` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec referente ao responsável familiar. |  | `oficial` |
| 132 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão criptografado (LEDI: cpfCidadao). |  | `oficial` |
| 133 | `nu_cpf_responsavel` | `character varying(11)` | não |  | CPF do responsável familiar criptografado (LEDI: cpfResponsavelFamiliar). |  | `oficial` |
| 134 | `co_dim_povo_comunidad_trad` | `bigint` | não | FK → tb_dim_povo_comunidad_trad | Código do povo ou comunidade tradicional do cidadão. Campo co_seq_dim_povo_comunidad_trad da tb_dim_povo_comunidad_trad. |  | `oficial` |
| 135 | `st_comeu_que_tinha_dnheir_acab` | `integer` | não |  | Indica se nos últimos três meses o cidadão comeu apenas alguns alimentos que ainda tinha porque o dinheiro acabou (LEDI: comeuAlgunsAlimentosQueTinhaDinheiroAcabou). |  | `oficial` |
| 136 | `st_alimentos_acab_sem_dinheiro` | `integer` | não |  | Indica se nos últimos três meses os alimentos acabaram antes que houvesse dinheiro para comprar mais (LEDI: alimentosAcabaramAntesTerDinheiroComprarMais). |  | `oficial` |
| 137 | `st_defi_tea` | `integer` | não |  | Indica se o cidadão possui Transtorno do Espectro Autista (TEA) |  | `oficial` |
| 138 | `nu_dnv_cidadao` | `character varying(15)` | não |  | Número da Declaração de Nascido Vivo do cidadão (LEDI: dnv). |  | `oficial` |
| 139 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF (LEDI: stNaoPossuiCpf). |  | `oficial` |
| 140 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 141 | `co_dim_tipo_sanguineo` | `bigint` | não | FK → tb_dim_tipo_sanguineo | Código do tipo sanguíneo do cidadão. Campo co_seq_dim_tipo_sanguineo da tb_dim_tipo_sanguineo. |  | `oficial` |
| 142 | `co_dim_estado_civil` | `bigint` | não | FK → tb_dim_estado_civil | Código do estado civil do cidadão. Campo co_seq_dim_estado_civil da tb_dim_estado_civil. |  | `oficial` |
| 143 | `st_beneficio_bolsa_familia` | `integer` | não |  | Indica o(s) tipo(s) de benefício que o cidadão recebe (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 144 | `st_beneficio_cesta_alimento` | `integer` | não |  | Indica o(s) tipo(s) de benefício que o cidadão recebe (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 145 | `st_beneficio_leite_nao_humano` | `integer` | não |  | Indica o(s) tipo(s) de benefício que o cidadão recebe (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 146 | `st_beneficio_nao_recebe` | `integer` | não |  | Indica o(s) tipo(s) de benefício que o cidadão recebe (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 147 | `st_beneficio_outros` | `integer` | não |  | Indica o(s) tipo(s) de benefício que o cidadão recebe (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 148 | `st_beneficio_aposentado` | `integer` | não |  | Indica o(s) tipo(s) de benefício que o cidadão recebe (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 149 | `st_beneficio_prest_continuada` | `integer` | não |  | Indica o(s) tipo(s) de benefício que o cidadão recebe (LEDI: statusRecebeBeneficio). |  | `oficial` |
| 150 | `st_cidadao_aldeado` | `integer` | não |  | Indica se o cidadão reside em aldeia indígena. |  | `oficial` |
| 151 | `co_dim_tipo_socioeducativo` | `bigint` | não | FK → tb_dim_tipo_socioeducativo | Código do tipo de atendimento socioeducativo. Campo co_seq_tipo_socioeducativo da tb_dim_tipo_socioeducativo. |  | `oficial` |
| 152 | `co_dim_tempo_socioeducativo` | `bigint` | não | FK → tb_dim_tempo_socioeducativo | Código do tempo de atendimento socioeducativo. Campo co_seq_tempo_socioeducativo da tb_dim_tempo_socioeducativo. |  | `oficial` |
| 153 | `st_atend_socioeducativo` | `integer` | não |  | Indica se o cidadão está em atendimento socioeducativo. |  | `oficial` |

Referenciada por: `tb_fat_cidadao_aldeado`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
