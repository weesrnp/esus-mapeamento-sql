# tb_cidadao

Tipo: tabela  
Grupo: cadastro_e_territorio  
Colunas: 85

| # | Coluna | Tipo | Obrigatória | Chave |
|--:|---|---|:-:|---|
| 1 | `co_seq_cidadao` | `bigint` | sim | PK |
| 2 | `st_desconhece_nome_mae` | `integer` | sim |  |
| 3 | `co_localidade` | `bigint` | não | FK → tb_localidade |
| 4 | `nu_area` | `character varying(3)` | não |  |
| 5 | `nu_micro_area` | `character varying(3)` | não |  |
| 6 | `nu_nis_pis_pasep` | `character varying(50)` | não |  |
| 7 | `dt_atualizado` | `timestamp without time zone` | não |  |
| 8 | `nu_cns_responsavel` | `character varying(16)` | não |  |
| 9 | `no_responsavel` | `character varying(255)` | não |  |
| 10 | `dt_nascimento_responsavel` | `timestamp without time zone` | não |  |
| 11 | `nu_cns_cuidador` | `character varying(16)` | não |  |
| 12 | `no_cuidador` | `character varying(255)` | não |  |
| 13 | `dt_nascimento_cuidador` | `timestamp without time zone` | não |  |
| 14 | `tp_cds_cuidador` | `bigint` | não | FK → tb_cds_tipo_cuidador |
| 15 | `co_unico_cidadao` | `character varying(96)` | sim |  |
| 16 | `co_nacionalidade` | `bigint` | sim | FK → tb_nacionalidade |
| 17 | `co_pais_nascimento` | `bigint` | não | FK → tb_pais |
| 18 | `co_unico_ultima_ficha` | `character varying(96)` | não |  |
| 19 | `dt_ultima_ficha` | `date` | não |  |
| 20 | `st_registro_cadsus` | `integer` | não |  |
| 21 | `dt_atualizado_cadsus` | `date` | não |  |
| 22 | `st_desconhece_nome_pai` | `integer` | não |  |
| 23 | `dt_naturalizacao` | `timestamp with time zone` | não |  |
| 24 | `dt_entrada_brasil` | `timestamp with time zone` | não |  |
| 25 | `nu_portaria_naturalizacao` | `character varying(16)` | não |  |
| 26 | `st_fora_area` | `integer` | não |  |
| 27 | `st_infrm_orientacao_sexual` | `integer` | não |  |
| 28 | `tp_orientacao_sexual` | `character varying(25)` | não |  |
| 29 | `st_infrm_identidade_genero` | `integer` | não |  |
| 30 | `tp_identidade_genero` | `character varying(25)` | não |  |
| 31 | `st_compartilhamento_prontuario` | `integer` | não |  |
| 32 | `st_ativo` | `integer` | não |  |
| 33 | `st_nao_possui_cuidador` | `integer` | não |  |
| 34 | `nu_cpf` | `character varying(11)` | não |  |
| 35 | `nu_cns` | `character varying(16)` | não |  |
| 36 | `no_cidadao` | `character varying(500)` | não |  |
| 37 | `no_cidadao_filtro` | `character varying(600)` | não |  |
| 38 | `co_escolaridade` | `bigint` | não | FK → tb_escolaridade |
| 39 | `co_raca_cor` | `bigint` | não | FK → tb_raca_cor |
| 40 | `co_etnia` | `bigint` | não | FK → tb_etnia |
| 41 | `co_estado_civil` | `bigint` | não | FK → tb_estado_civil |
| 42 | `co_cbo` | `bigint` | não | FK → tb_cbo |
| 43 | `dt_nascimento` | `date` | não |  |
| 44 | `dt_obito` | `date` | não |  |
| 45 | `no_mae` | `character varying(500)` | não |  |
| 46 | `no_mae_filtro` | `character varying(600)` | não |  |
| 47 | `no_pai` | `character varying(500)` | não |  |
| 48 | `no_social` | `character varying(255)` | não |  |
| 49 | `st_faleceu` | `integer` | não |  |
| 50 | `nu_documento_obito` | `character varying(255)` | não |  |
| 51 | `st_dados_obito_cadsus` | `integer` | não |  |
| 52 | `no_localidade_exterior` | `character varying(255)` | não |  |
| 53 | `co_pais_exterior` | `bigint` | não | FK → tb_pais |
| 54 | `ds_cep` | `character varying(8)` | não |  |
| 55 | `ds_complemento` | `character varying(50)` | não |  |
| 56 | `ds_ponto_referencia` | `character varying(100)` | não |  |
| 57 | `ds_logradouro` | `character varying(150)` | não |  |
| 58 | `co_uf` | `bigint` | não | FK → tb_uf |
| 59 | `co_localidade_endereco` | `bigint` | não | FK → tb_localidade |
| 60 | `nu_numero` | `character varying(20)` | não |  |
| 61 | `st_sem_numero` | `integer` | não |  |
| 62 | `no_bairro` | `character varying(255)` | não |  |
| 63 | `no_bairro_filtro` | `character varying(255)` | não |  |
| 64 | `tp_logradouro` | `bigint` | não | FK → tb_tipo_logradouro |
| 65 | `nu_telefone_residencial` | `character varying(255)` | não |  |
| 66 | `nu_telefone_celular` | `character varying(255)` | não |  |
| 67 | `nu_telefone_contato` | `character varying(255)` | não |  |
| 68 | `ds_email` | `character varying(255)` | não |  |
| 69 | `st_ativo_para_exibicao` | `integer` | não |  |
| 70 | `st_unificado` | `integer` | sim |  |
| 71 | `st_territorio_utiliza_cpf` | `integer` | não |  |
| 72 | `nu_cpf_cuidador` | `character varying(11)` | não |  |
| 73 | `nu_cpf_responsavel` | `character varying(11)` | não |  |
| 74 | `no_tipo_sanguineo` | `character varying(22)` | não |  |
| 75 | `no_sexo` | `character varying(24)` | não |  |
| 76 | `co_aldeia_residencia` | `bigint` | não | FK → tb_aldeia |
| 77 | `co_tipo_endereco` | `bigint` | não | FK → tb_tipo_endereco |
| 78 | `co_polo_base_residencia` | `bigint` | não | FK → tb_polo_base |
| 79 | `co_dsei_residencia` | `bigint` | não | FK → tb_dsei |
| 80 | `nu_familia` | `character varying(7)` | não |  |
| 81 | `st_cpf_recebido_cadsus` | `integer` | não |  |
| 82 | `nu_dnv` | `character varying(15)` | não |  |
| 83 | `st_nao_possui_cpf` | `integer` | não |  |
| 84 | `co_justifica_nao_possui_cpf` | `bigint` | não | FK → tb_justifica_nao_possui_cpf |
| 85 | `dt_ultima_recusa` | `date` | não |  |

Referenciada por: `rl_grupo_part_ativ_col_cidadao`, `tb_ativ_col_observacao_cidadao`, `tb_ativ_col_registro_particip`, `tb_cidadao_aldeado`, `tb_cidadao_grupo`, `tb_cidadao_nucleo_familiar`, `tb_cidadao_unificacao_base`, `tb_cidadao_vinculacao_equipe`, `tb_condicoes_saude_auto`, `tb_info_socio_economicas`, `tb_info_sociodemograficas`, `tb_justificativa_status_ciddao`, `tb_lista_espera`, `tb_periodo_ausencia`, `tb_pessoa_fisica_imagem`, `tb_prontuario`, `tb_situacao_rua`, `tb_territorio_cidadao_erro`
