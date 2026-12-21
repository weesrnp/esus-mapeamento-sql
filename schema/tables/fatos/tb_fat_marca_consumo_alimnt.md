# tb_fat_marca_consumo_alimnt

Tipo: tabela  
Grupo: fatos  
Colunas: 65  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_marca_consumo_alimnt é populada sempre que os dados de um Marcador de Consumo Alimentar são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_marca_con_almnt` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente para o registro de marcadores de consumo alimentar. |  | `inferida` |
| 2 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 3 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 4 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de sáude do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 5 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 6 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 7 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 8 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 9 | `co_dim_sexo` | `bigint` | não | FK → tb_dim_sexo | Código do sexo. Campo co_seq_dim_faixa_sexo da tb_dim_sexo. |  | `oficial` |
| 10 | `co_dim_local_atendimento` | `bigint` | não | FK → tb_dim_local_atendimento | Código do local de atendimento. Campo co_seq_dim_local_atendimento da tb_dim_local_atendimento. |  | `oficial` |
| 11 | `co_dim_faixa_etaria` | `bigint` | não | FK → tb_dim_faixa_etaria | Código da faixa etária. Campo co_seq_dim_faixa_etaria da tb_dim_faixa_etaria. |  | `oficial` |
| 12 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 13 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 14 | `dt_nascimento` | `date` | não |  | Data de nascimento do cidadão (LEDI: dataNascimento). |  | `oficial` |
| 15 | `nu_resp_menor_6_meses_1` | `integer` | não |  | A criança ontem tomou leite do peito? (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 16 | `nu_resp_menor_6_meses_2` | `integer` | não |  | Ontem a criança consumiu: Mingau (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 17 | `nu_resp_menor_6_meses_3` | `integer` | não |  | Ontem a criança consumiu: Água / Chá (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 18 | `nu_resp_menor_6_meses_4` | `integer` | não |  | Ontem a criança consumiu: Leite de vaca (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 19 | `nu_resp_menor_6_meses_5` | `integer` | não |  | Ontem a criança consumiu: Fórmula infantil (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 20 | `nu_resp_menor_6_meses_6` | `integer` | não |  | Ontem a criança consumiu: Suco de fruta (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 21 | `nu_resp_menor_6_meses_7` | `integer` | não |  | Ontem a criança consumiu: Fruta (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 22 | `nu_resp_menor_6_meses_8` | `integer` | não |  | Ontem a criança consumiu: Comida de sal (de panela, papa ou sopa) (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 23 | `nu_resp_menor_6_meses_9` | `integer` | não |  | Ontem a criança consumiu: Outros alimentos / bebidas (LEDI: PerguntaQuestionarioCriancasMenoresSeisMeses). |  | `oficial` |
| 24 | `nu_resp_de_6_a_23_meses_1` | `integer` | não |  | A criança ontem tomou leite do peito? (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 25 | `nu_resp_de_6_a_23_meses_2` | `integer` | não |  | Ontem, a criança comeu fruta inteira, em pedaço ou amassada? (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 26 | `nu_resp_de_6_a_23_meses_3` | `integer` | não |  | Se sim, quantas vezes? (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 27 | `nu_resp_de_6_a_23_meses_4` | `integer` | não |  | Ontem a criança comeu comida de sal (de panela, papa ou sopa)? (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 28 | `nu_resp_de_6_a_23_meses_5` | `integer` | não |  | Se sim, quantas vezes? (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 29 | `nu_resp_de_6_a_23_meses_6` | `integer` | não |  | Se sim, essa comida foi oferecida: (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 30 | `nu_resp_de_6_a_23_meses_7` | `integer` | não |  | Ontem a criança consumiu: Outro leite que não o leite do peito (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 31 | `nu_resp_de_6_a_23_meses_8` | `integer` | não |  | Ontem a criança consumiu: Mingau com leite (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 32 | `nu_resp_de_6_a_23_meses_9` | `integer` | não |  | Ontem a criança consumiu: Iogurte (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 33 | `nu_resp_de_6_a_23_meses_10` | `integer` | não |  | Ontem a criança consumiu: Legumes (não considerar os utilizados como temperos, nem batata, mandioca / aipim / macaxeira, cará e inhame) (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 34 | `nu_resp_de_6_a_23_meses_11` | `integer` | não |  | Ontem a criança consumiu: Vegetal ou fruta de cor alaranjada (abóbora ou jerimum, cenoura, mamão, manga) ou folhas verde-escuras (couve, caruru, beldroega, bertalha, espinafre, mostarda) (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 35 | `nu_resp_de_6_a_23_meses_12` | `integer` | não |  | Ontem a criança consumiu: Verdura de folha (alface, acelga, repolho) (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 36 | `nu_resp_de_6_a_23_meses_13` | `integer` | não |  | Ontem a criança consumiu: Carne (boi, frango, peixe, porco, miúdos, outras) ou ovo (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 37 | `nu_resp_de_6_a_23_meses_14` | `integer` | não |  | Ontem a criança consumiu: Fígado (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 38 | `nu_resp_de_6_a_23_meses_15` | `integer` | não |  | Ontem a criança consumiu: Feijão (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 39 | `nu_resp_de_6_a_23_meses_16` | `integer` | não |  | Ontem a criança consumiu: Arroz, batata, inhame, aipim / macaxeira / mandioca, farinha ou macarrão (sem ser instantâneo) (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 40 | `nu_resp_de_6_a_23_meses_17` | `integer` | não |  | Ontem a criança consumiu: Hambúrguer e / ou embutidos (presunto, mortadela, salame, linguiça, salsicha) (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 41 | `nu_resp_de_6_a_23_meses_18` | `integer` | não |  | Ontem a criança consumiu: Bebidas adoçadas (refrigerante, suco de caixinha, suco em pó, água de coco de caixinha, xaropes de guaraná / groselha ou suco de fruta com adição de açúcar) (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 42 | `nu_resp_de_6_a_23_meses_19` | `integer` | não |  | Ontem a criança consumiu: Macarrão instantâneo, salgadinhos de pacote ou biscoitos salgados (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 43 | `nu_resp_de_6_a_23_meses_20` | `integer` | não |  | Ontem a criança consumiu: Biscoito recheado, doces ou guloseimas (balas, pirulitos, chiclete, caramelo, gelatina) (LEDI: PerguntaQuestionarioCriancasDeSeisVinteTresMeses). |  | `oficial` |
| 44 | `nu_resp_2_anos_ou_mais_1` | `integer` | não |  | Quais refeições você faz ao longo do dia? Almoço (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 45 | `st_resp_2_anos_ou_mais_2_1` | `integer` | não |  | Quais refeições você faz ao longo do dia? Café da manhã (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 46 | `st_resp_2_anos_ou_mais_2_2` | `integer` | não |  | Quais refeições você faz ao longo do dia? Lanche da manhã (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 47 | `st_resp_2_anos_ou_mais_2_3` | `integer` | não |  | Quais refeições você faz ao longo do dia? Almoço (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 48 | `st_resp_2_anos_ou_mais_2_4` | `integer` | não |  | Quais refeições você faz ao longo do dia? Lanche da tarde (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 49 | `st_resp_2_anos_ou_mais_2_5` | `integer` | não |  | Quais refeições você faz ao longo do dia? Jantar (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 50 | `st_resp_2_anos_ou_mais_2_6` | `integer` | não |  | Quais refeições você faz ao longo do dia? Ceia (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 51 | `nu_resp_2_anos_ou_mais_3` | `integer` | não |  | Ontem você consumiu: Feijão (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 52 | `nu_resp_2_anos_ou_mais_4` | `integer` | não |  | Ontem você consumiu: Frutas frescas (não considerar suco de frutas) (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 53 | `nu_resp_2_anos_ou_mais_5` | `integer` | não |  | Ontem você consumiu: Verduras e / ou legumes (não considerar batata, mandioca, aipim, macaxeira, cará e inhame) (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 54 | `nu_resp_2_anos_ou_mais_6` | `integer` | não |  | Ontem você consumiu: Hambúrguer e / ou embutidos (presunto, mortadela, salame, linguiça, salsicha) (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 55 | `nu_resp_2_anos_ou_mais_7` | `integer` | não |  | Ontem você consumiu: Bebidas adoçadas (refrigerante, suco de caixinha, suco em pó, água de coco de caixinha, xaropes de guaraná / groselha ou suco de fruta com adição de açúcar) (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 56 | `nu_resp_2_anos_ou_mais_8` | `integer` | não |  | Ontem você consumiu: Macarrão instantâneo, salgadinhos de pacote ou biscoitos salgados (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 57 | `nu_resp_2_anos_ou_mais_9` | `integer` | não |  | Ontem você consumiu: Biscoito recheado, doces ou guloseimas (balas, pirulitos, chiclete, caramelo, gelatina) (LEDI: PerguntaQuestionarioCriancasComMaisDoisAnos). |  | `oficial` |
| 58 | `no_nome` | `character varying(225)` | não |  | Nome do cidadão (armazenado criptografado) |  | `oficial` |
| 59 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados. Caso o registro seja gerado dentro do PEC terá o mesmo valor do campo nu_uuid_ficha. |  | `oficial` |
| 60 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 61 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 62 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 63 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 64 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 65 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF (LEDI: stCidadaoNaoPossuiCpf). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
