# tb_ods_cidadaos_vinculados

Tipo: tabela  
Grupo: cadastro_e_territorio  
Colunas: 59  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela da camada ODS (antiga tb_acomp_cidadaos_vinculados até a 5.5.25; renomeada na 5.5.32) com o estado corrente de cadastro e vínculo de cada cidadão com uma equipe. Sem histórico. A coluna co_fat_cidadao_pec foi removida na 5.6.4; relacione às tabelas fato via co_cidadao.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_acomp_cidadaos_vinc` | `bigint` | sim | PK | Chave primária. Código sequencial da tabela. |  | `oficial` |
| 2 | `no_cidadao` | `character varying(255)` | não |  | Nome completo do cidadão. |  | `oficial` |
| 3 | `no_social_cidadao` | `character varying(255)` | não |  | Nome social do cidadão. |  | `oficial` |
| 4 | `dt_nascimento_cidadao` | `date` | não |  | Data de nascimento do cidadão. |  | `oficial` |
| 5 | `no_sexo_cidadao` | `character varying(15)` | não |  | Descrição do sexo do cidadão. |  | `oficial` |
| 6 | `tp_identidade_genero_cidadao` | `character varying(25)` | não |  | Identidade de gênero declarada pelo cidadão. |  | `oficial` |
| 7 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão. |  | `oficial` |
| 8 | `nu_cns_cidadao` | `character varying(16)` | não |  | CNS do cidadão. |  | `oficial` |
| 9 | `st_usar_cadastro_individual` | `integer` | não |  | Indica se a opção 'Utilizando a informação do Cadastro Individual do cidadão' foi marcada ao vincular o cidadão à equipe. | 0 - Não; 1 - Sim | `oficial` |
| 10 | `st_possui_fci` | `integer` | sim |  | Indica se o cidadão possui Ficha de Cadastro Individual (FCI). | 0 - Não; 1 - Sim | `oficial` |
| 11 | `st_possui_fcdt` | `integer` | sim |  | Indica se o cidadão possui vínculo com Cadastro Domiciliar e Territorial (FCDT). | 0 - Não; 1 - Sim | `oficial` |
| 12 | `nu_telefone_celular` | `character varying(255)` | não |  | Número do telefone celular do cidadão. |  | `oficial` |
| 13 | `nu_telefone_contato` | `character varying(255)` | não |  | Número do telefone de contato do cidadão. |  | `oficial` |
| 14 | `co_unico_ultima_ficha` | `character varying(96)` | não |  | UUID da última FCI associada ao cidadão, correspondente a nu_uuid_ficha da tb_fat_cad_individual. |  | `oficial` |
| 15 | `dt_ultima_atualizacao_cidadao` | `date` | não |  | Data da última atualização dos dados do cidadão. |  | `oficial` |
| 16 | `co_cidadao` | `bigint` | sim |  | Código identificador civil do cidadão. Chave recomendada para ligar às tabelas fato via tb_fat_cidadao_pec.co_cidadao após a remoção de co_fat_cidadao_pec (5.6.4). | Filtrar tb_fat_cidadao_pec.st_deletar <> 1 e desempatar pelo maior co_seq_fat_cidadao_pec. Fallback por CPF/CNS apenas quando co_cidadao IS NULL, validando unicidade na base inteira antes do recorte. | `campo` |
| 17 | `no_responsavel` | `character varying(255)` | não |  | Nome do responsável pelo cidadão, obtido pelo vínculo de responsável familiar no Cadastro Individual. |  | `oficial` |
| 18 | `nu_fone_residencial` | `character varying(255)` | não |  | Número do telefone residencial do cidadão. |  | `oficial` |
| 19 | `nu_cnes_vinc_equipe` | `character varying(20)` | não |  | CNES da unidade de saúde responsável pelo cidadão conforme o vínculo corrente. |  | `oficial` |
| 20 | `dt_atualizacao_fcd` | `date` | não |  | Data de atualização do Cadastro Domiciliar e Territorial (FCDT) que originou os dados domiciliares. |  | `oficial` |
| 21 | `nu_ine_vinc_equipe` | `character varying(255)` | não |  | INE da equipe responsável pelo cidadão conforme o vínculo corrente. |  | `oficial` |
| 22 | `no_equipe_vinc_equipe` | `character varying(255)` | não |  | Nome da equipe responsável pelo cidadão conforme o vínculo corrente. |  | `oficial` |
| 23 | `nu_micro_area_tb_cidadao` | `character varying(3)` | não |  | Número da microárea definida no Cadastro Individual do Cidadão. |  | `oficial` |
| 24 | `nu_micro_area_domicilio` | `character varying(3)` | não |  | Número da microárea definida no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 25 | `no_tipo_logradouro_tb_cidadao` | `character varying(255)` | não |  | Nome do tipo de logradouro definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 26 | `ds_logradouro_tb_cidadao` | `character varying(150)` | não |  | Logradouro definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 27 | `nu_numero_tb_cidadao` | `character varying(20)` | não |  | Número do endereço definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 28 | `st_sem_numero_tb_cidadao` | `integer` | não |  | Indicador de endereço sem número no Cadastro Individual do Cidadão. | 0 - Não; 1 - Sim (nota: a doc Bridge 8.7.5 escreve 'possui um número definido', possível inversão de redação em relação ao nome da coluna). | `inferida` |
| 29 | `ds_complemento_tb_cidadao` | `character varying(50)` | não |  | Complemento do endereço definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 30 | `no_bairro_tb_cidadao` | `character varying(255)` | não |  | Nome do bairro definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 31 | `no_municipio_tb_cidadao` | `character varying(255)` | não |  | Nome do município definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 32 | `sg_uf_tb_cidadao` | `character varying(255)` | não |  | Sigla da UF definida no Cadastro Individual do Cidadão. |  | `oficial` |
| 33 | `ds_cep_tb_cidadao` | `character varying(8)` | não |  | CEP definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 34 | `no_tipo_logradouro_domicilio` | `character varying(255)` | não |  | Nome do tipo de logradouro definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 35 | `ds_logradouro_domicilio` | `character varying(256)` | não |  | Logradouro definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 36 | `nu_numero_domicilio` | `character varying(255)` | não |  | Número do endereço definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 37 | `st_sem_numero_domicilio` | `integer` | não |  | Indicador de endereço sem número no Cadastro Domiciliar e Territorial vinculado. | 0 - Não; 1 - Sim (nota: a doc Bridge 8.7.5 escreve 'possui um número definido', possível inversão de redação em relação ao nome da coluna). | `inferida` |
| 38 | `ds_complemento_domicilio` | `character varying(256)` | não |  | Complemento do endereço definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 39 | `no_bairro_domicilio` | `character varying(255)` | não |  | Nome do bairro definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 40 | `no_municipio_domicilio` | `character varying(255)` | não |  | Nome do município definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 41 | `sg_uf_domicilio` | `character varying(255)` | não |  | Sigla da UF definida no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 42 | `ds_cep_domicilio` | `character varying(8)` | não |  | CEP definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 43 | `ds_logradouro_tb_cidadao_filtr` | `character varying(150)` | não |  | Versão normalizada do logradouro do Cadastro Individual do Cidadão, para otimização de buscas. |  | `oficial` |
| 44 | `no_bairro_tb_cidadao_filtro` | `character varying(255)` | não |  | Versão normalizada do bairro do Cadastro Individual do Cidadão, para otimização de buscas. |  | `oficial` |
| 45 | `ds_logradouro_domicilio_filtro` | `character varying(256)` | não |  | Versão normalizada do logradouro do Cadastro Domiciliar e Territorial, para otimização de buscas. |  | `oficial` |
| 46 | `no_bairro_domicilio_filtro` | `character varying(255)` | não |  | Versão normalizada do bairro do Cadastro Domiciliar e Territorial, para otimização de buscas. |  | `oficial` |
| 47 | `co_cds_domicilio` | `bigint` | não |  | Código identificador do domicílio vinculado, relacionado a co_seq_cds_domicilio da tb_cds_domicilio. |  | `oficial` |
| 48 | `ds_tipo_localizacao_domicilio` | `character varying(255)` | não |  | Descrição da localização do domicílio vinculado, relacionada a ds_tipo_localizacao da tb_dim_tipo_localizacao. |  | `oficial` |
| 49 | `no_raca_cor` | `character varying(50)` | não |  | Nome da raça/cor do cidadão. |  | `oficial` |
| 50 | `co_tipo_endereco_tb_cidadao` | `bigint` | não |  | Código do tipo de endereço definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 51 | `no_dsei_tb_cidadao` | `character varying(255)` | não |  | Nome do Distrito Sanitário Especial Indígena (DSEI) definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 52 | `no_polo_base_tb_cidadao` | `character varying(100)` | não |  | Nome do polo base definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 53 | `no_aldeia_tb_cidadao` | `character varying(100)` | não |  | Nome da aldeia definida no Cadastro Individual do Cidadão. |  | `oficial` |
| 54 | `nu_familia_tb_cidadao` | `character varying(7)` | não |  | Número da família definido no Cadastro Individual do Cidadão. |  | `oficial` |
| 55 | `co_tipo_endereco_domicilio` | `bigint` | não |  | Código do tipo de endereço definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 56 | `no_dsei_domicilio` | `character varying(255)` | não |  | Nome do Distrito Sanitário Especial Indígena (DSEI) definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 57 | `no_polo_base_domicilio` | `character varying(100)` | não |  | Nome do polo base definido no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 58 | `no_aldeia_domicilio` | `character varying(100)` | não |  | Nome da aldeia definida no Cadastro Domiciliar e Territorial vinculado. |  | `oficial` |
| 61 | `co_unico_domicilio` | `character varying(96)` | não |  | Identificador único do domicílio vinculado no território, relacionado a co_unico_domicilio da tb_cds_domicilio. Nulo sem vínculo domiciliar. | Adicionado na 5.6.2. | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
