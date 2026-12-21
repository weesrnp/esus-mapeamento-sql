# tb_fat_cad_domiciliar

Tipo: tabela  
Grupo: fatos  
Colunas: 70  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_cad_domiciliar é populada sempre que os dados de um Cadastro Domiciliar e Territorial são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_cad_domiciliar` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuid). |  | `oficial` |
| 3 | `nu_uuid_ficha_origem` | `character varying(92)` | não |  | UUID original do modelo de informação de origem. Utilizado para vincular visitas domiciliares ao domicílio cadastrado (LEDI: uuidFichaOriginadora). |  | `oficial` |
| 4 | `qt_morador` | `integer` | não |  | Quantidade de moradores no domicílio (LEDI: nuMoradores). |  | `oficial` |
| 5 | `nu_comodo` | `integer` | não |  | Número de cômodos do domicílio (LEDI: nuComodos). |  | `oficial` |
| 6 | `st_recusa_cadastro` | `integer` | não |  | Indica se houve recusa ao cadastramento do domicílio (LEDI: statusTermoRecusa). |  | `oficial` |
| 7 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 8 | `co_dim_tipo_imovel` | `bigint` | não | FK → tb_dim_tipo_imovel | Código do tipo de imóvel. Campo co_seq_dim_tipo_imovel da tb_dim_tipo_imovel. |  | `oficial` |
| 9 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 10 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 11 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 12 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 13 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 14 | `co_dim_tempo_validade` | `bigint` | não | FK → tb_dim_tempo | Armazena a data de validade do cadastro de forma estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 15 | `co_dim_tempo_validade_recusa` | `bigint` | não | FK → tb_dim_tempo | Armazena a data de validade em caso de recusa de cadastro. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 16 | `co_dim_tipo_logradouro` | `bigint` | não | FK → tb_dim_tipo_logradouro | Código do tipo de logradouro. Campo co_seq_dim_tipo_logradouro da tb_dim_tipo_logradouro. |  | `oficial` |
| 17 | `co_dim_municipio_cidadao` | `bigint` | não | FK → tb_dim_municipio | Código do município de localização do domicílio. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 18 | `co_dim_tipo_situacao_moradia` | `bigint` | não | FK → tb_dim_tipo_situacao_moradia | Código da situação de moradia. Campo co_seq_dim_tipo_situacao_moradia da tb_dim_tipo_situacao_moradia. |  | `oficial` |
| 19 | `co_dim_tipo_localizacao` | `bigint` | não | FK → tb_dim_tipo_localizacao | Código da localização (urbana/rural). Campo co_seq_dim_tipo_localizacao da tb_dim_tipo_localizacao. |  | `oficial` |
| 20 | `co_dim_tipo_domicilio` | `bigint` | não | FK → tb_dim_tipo_domicilio | Código do tipo de domicílio. Campo co_seq_dim_tipo_domicilio da tb_dim_tipo_domicilio. |  | `oficial` |
| 21 | `co_dim_tipo_posse_terra` | `bigint` | não | FK → tb_dim_tipo_posse_terra | Código do tipo de posse da terra. Campo co_seq_dim_tipo_posse_terra da tb_dim_tipo_posse_terra. |  | `oficial` |
| 22 | `co_dim_tipo_acesso_domicilio` | `bigint` | não | FK → tb_dim_tipo_acesso_domicilio | Código do tipo de acesso ao domicílio. Campo co_seq_dim_tipo_acesso_domicilio da tb_dim_tipo_acesso_domicilio. |  | `oficial` |
| 23 | `co_dim_tipo_material_parede` | `bigint` | não | FK → tb_dim_tipo_material_parede | Código do tipo de material predominante das paredes. Campo co_seq_dim_tipo_material_parede da tb_dim_tipo_material_parede. |  | `oficial` |
| 24 | `co_dim_tipo_abastecimento_agua` | `bigint` | não | FK → tb_dim_tipo_abastecimento_agua | Código do tipo de abastecimento de água. Campo co_seq_dim_tipo_abastecimento_agua da tb_dim_tipo_abastecimento_agua. |  | `oficial` |
| 25 | `co_dim_tipo_tratamento_agua` | `bigint` | não | FK → tb_dim_tipo_tratamento_agua | Código do tipo de tratamento da água. Campo co_seq_dim_tipo_tratamento_agua da tb_dim_tipo_tratamento_agua. |  | `oficial` |
| 26 | `co_dim_tipo_escoamento_sanitar` | `bigint` | não | FK → tb_dim_tipo_escoamento_sanitar | Código do tipo de escoamento sanitário. Campo co_seq_dim_tipo_escoamento_sanitar da tb_dim_tipo_escoamento_sanitar. |  | `oficial` |
| 27 | `co_dim_tipo_destino_lixo` | `bigint` | não | FK → tb_dim_tipo_destino_lixo | Código do tipo de destino do lixo. Campo co_seq_dim_tipo_destino_lixo da tb_dim_tipo_destino_lixo. |  | `oficial` |
| 28 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 29 | `st_disp_energia` | `integer` | não |  | Indica disponibilidade de energia elétrica no domicílio (LEDI: stDisponibilidadeEnergiaEletrica). |  | `oficial` |
| 30 | `st_animal_domiciliar` | `integer` | não |  | Indica presença de animais no domicílio. |  | `oficial` |
| 31 | `qt_animal_domiciliar` | `integer` | não |  | Quantidade de animais no domicílio. |  | `oficial` |
| 32 | `st_animal_gato` | `integer` | não |  | Indica presença de gato no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 33 | `st_animal_cachorro` | `integer` | não |  | Indica presença de cachorro no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 34 | `st_animal_passaro` | `integer` | não |  | Indica presença de pássaro no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 35 | `st_animal_outros` | `integer` | não |  | Indica presença de outros animais no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 36 | `st_outros_prof_vinclds` | `integer` | não |  | Indica se existem outros profissionais vinculados ao domicílio (LEDI: stOutrosProfissionaisVinculados). |  | `oficial` |
| 37 | `nu_micro_area` | `character varying(3)` | não |  | Número da microárea onde o domicílio está localizado (LEDI: microArea). |  | `oficial` |
| 38 | `st_processo_linha_tempo` | `integer` | não |  | Flag de controle de processamento na linha do tempo. |  | `oficial` |
| 39 | `st_processo_familia` | `integer` | não |  | Flag de controle de processamento de família. |  | `oficial` |
| 40 | `st_familias` | `integer` | não |  | Flag que indica presença de famílias vinculadas ao domicílio. |  | `oficial` |
| 41 | `ds_filtro_tipo_renda_familiar` | `character varying(4000)` | não |  | Campo de filtro com os tipos de renda familiar registrados (LEDI: rendaFamiliar). |  | `oficial` |
| 42 | `nu_cep` | `character varying(33)` | não |  | CEP do logradouro do domicílio (LEDI: cep). |  | `oficial` |
| 43 | `no_logradouro` | `character varying(288)` | não |  | Nome do logradouro do domicílio (LEDI: nomeLogradouro). |  | `oficial` |
| 44 | `nu_num_logradouro` | `character varying(64)` | não |  | Número do logradouro do domicílio (LEDI: numero). |  | `oficial` |
| 45 | `no_complemento` | `character varying(545)` | não |  | Complemento do endereço do domicílio (LEDI: complemento). |  | `oficial` |
| 46 | `no_bairro` | `character varying(545)` | não |  | Nome do bairro do domicílio. |  | `oficial` |
| 47 | `no_ponto_referencia` | `character varying(200)` | não |  | Ponto de referência do domicílio (LEDI: pontoReferencia). |  | `oficial` |
| 48 | `nu_telefone_residencia` | `character varying(64)` | não |  | Telefone da residência (LEDI: telefoneResidencia). |  | `oficial` |
| 49 | `nu_telefone_contato` | `character varying(64)` | não |  | Telefone de contato do domicílio (LEDI: telefoneContato). |  | `oficial` |
| 50 | `no_instituicao_nome` | `character varying(225)` | não |  | Nome da instituição de permanência (LEDI: nomeInstituicaoPermanencia). |  | `oficial` |
| 51 | `no_instituicao_cargo` | `character varying(225)` | não |  | Cargo do responsável técnico na instituição de permanência (LEDI: cargoInstituicao). |  | `oficial` |
| 52 | `nu_instituicao_cns` | `character varying(33)` | não |  | CNS do responsável técnico da instituição de permanência (LEDI: cnsResponsavelTecnico). |  | `oficial` |
| 53 | `nu_instituicao_telefone` | `character varying(33)` | não |  | Telefone do responsável técnico da instituição de permanência (LEDI: telefoneResponsavelTecnico). |  | `oficial` |
| 54 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha (LEDI: uuidDadoSerializado). |  | `oficial` |
| 55 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 56 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 57 | `st_gerado_automaticamente` | `integer` | não |  | Indica se o registro foi gerado automaticamente pelo sistema. |  | `oficial` |
| 59 | `st_processa_familita_terrtro` | `integer` | não |  | Flag de controle de processamento de famílias no território. |  | `oficial` |
| 60 | `nu_latitude` | `double precision` | não |  | Latitude da localização geográfica do domicílio (LEDI: latitude). |  | `oficial` |
| 61 | `nu_longitude` | `double precision` | não |  | Longitude da localização geográfica do domicílio (LEDI: longitude). |  | `oficial` |
| 62 | `co_dim_tipo_origem_energ_eletr` | `bigint` | não | FK → tb_dim_tipo_origem_energ_elet | Código do tipo de origem da energia elétrica. Campo co_seq_dim_tipo_origem_energ_elet da tb_dim_tipo_origem_energ_elet. |  | `oficial` |
| 63 | `co_dim_tipo_endereco` | `bigint` | não | FK → tb_dim_tipo_endereco | Código do tipo de endereço. Campo co_seq_dim_tipo_endereco da tb_dim_tipo_endereco. |  | `oficial` |
| 64 | `co_dim_aldeia` | `bigint` | não | FK → tb_dim_aldeia | Código da aldeia indígena. Campo co_seq_dim_aldeia da tb_dim_aldeia. |  | `oficial` |
| 65 | `co_dim_municipio_aldeia` | `bigint` | não | FK → tb_dim_municipio | Código do município da aldeia. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 66 | `nu_residencia_indigena` | `character varying(64)` | não |  | Identificador da residência indígena. |  | `oficial` |
| 67 | `st_animal_macaco` | `integer` | não |  | Indica presença de macaco no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 68 | `st_animal_galinha` | `integer` | não |  | Indica presença de galinha no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 69 | `st_animal_porco` | `integer` | não |  | Indica presença de porco no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 70 | `st_animal_repteis` | `integer` | não |  | Indica presença de répteis no domicílio (LEDI: animaisNoDomicilio). |  | `oficial` |
| 71 | `st_ativo` | `integer` | não |  | Indica se o registro está ativo no sistema. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
