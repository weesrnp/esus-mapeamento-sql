# tb_fat_complementar

Tipo: tabela  
Grupo: fatos  
Colunas: 33  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> A tabela tb_fat_complementar é populada sempre que os dados de um registro de Síndrome neurológica por Zika / Microcefalia são processados.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_complementar` | `bigint` | sim | PK | Código de identificação sequencial criado automaticamente pelo sistema. |  | `oficial` |
| 2 | `nu_uuid_ficha` | `character varying(92)` | não |  | Identificador universalmente único do registro (LEDI: uuidFicha). |  | `oficial` |
| 3 | `co_dim_tipo_ficha` | `bigint` | não | FK → tb_dim_tipo_ficha | Código de identificação do tipo de modelo de informação. Campo co_seq_dim_tipo_ficha da tb_dim_tipo_ficha. |  | `oficial` |
| 4 | `co_dim_municipio` | `bigint` | não | FK → tb_dim_municipio | Código de identificação do município. Campo co_seq_dim_municipio da tb_dim_municipio. |  | `oficial` |
| 5 | `co_dim_tempo` | `bigint` | não | FK → tb_dim_tempo | Responsável por armazenar as datas de maneira estruturada. Campo co_seq_dim_tempo da tb_dim_tempo. |  | `oficial` |
| 6 | `co_dim_turno` | `bigint` | não | FK → tb_dim_turno | Código do turno. Campo co_seq_dim_turno da tb_dim_turno. |  | `oficial` |
| 7 | `co_dim_profissional` | `bigint` | não | FK → tb_dim_profissional | Código de identificação do profissional responsável. Campo co_seq_dim_profissional da tb_dim_profissional. |  | `oficial` |
| 8 | `co_dim_cbo` | `bigint` | não | FK → tb_dim_cbo | Código de identificação do CBO do profissional responsável. Campo co_seq_dim_cbo da tb_dim_cbo. |  | `oficial` |
| 9 | `co_dim_equipe` | `bigint` | não | FK → tb_dim_equipe | Código de identificação da equipe do profissional responsável. Campo co_seq_dim_equipe da tb_dim_equipe. |  | `oficial` |
| 10 | `co_dim_unidade_saude` | `bigint` | não | FK → tb_dim_unidade_saude | Código de identificação da unidade de saúde do profissional responsável. Campo co_seq_dim_unidade_saude da tb_dim_unidade_saude. |  | `oficial` |
| 11 | `nu_cns` | `character(15)` | não |  | CNS do cidadão (LEDI: cnsCidadao). |  | `oficial` |
| 12 | `nu_cns_responsavel` | `character(15)` | não |  | CNS do responsável pelo cidadão (LEDI: cnsResponsavelFamiliar). |  | `oficial` |
| 13 | `dt_teste_olhinho` | `date` | não |  | Data em que foi realizado o teste do olhinho (reflexo vermelho) (LEDI: dataRealizacaoTesteOlhinho). |  | `oficial` |
| 14 | `st_teste_olhinho` | `integer` | não |  | Resultado do teste do olhinho (LEDI: coResultadoTesteOlhinho). |  | `oficial` |
| 15 | `dt_exame_fundo_olho` | `date` | não |  | Data em que foi realizado o exame de fundo de olho (LEDI: dataRealizacaoExameFundoOlho). |  | `oficial` |
| 16 | `st_exame_fundo_olho` | `integer` | não |  | Resultado do exame de fundo de olho (LEDI: coResultadoExameFundoOlho). |  | `oficial` |
| 17 | `dt_teste_orelhinha` | `date` | não |  | Data em que foi realizado o teste da orelhinha (PEATE) (LEDI: dataRealizacaoTesteOrelhinha). |  | `oficial` |
| 18 | `st_teste_orelhinha` | `integer` | não |  | Resultado do teste da orelhinha (LEDI: coResultadoTesteOrelhinha). |  | `oficial` |
| 19 | `dt_transfontanela` | `date` | não |  | Data em que foi realizada a ultrassonografia transfontanela (LEDI: dataRealizacaoUSTransfontanela). |  | `oficial` |
| 20 | `st_transfontanela` | `integer` | não |  | Resultado da ultrassonografia transfontanela (LEDI: coResultadoUsTransfontanela). |  | `oficial` |
| 21 | `dt_tomografia` | `date` | não |  | Data em que foi realizada a tomografia computadorizada (LEDI: dataRealizacaoTomografiaComputadorizada). |  | `oficial` |
| 22 | `st_tomografia` | `integer` | não |  | Resultado da tomografia computadorizada (LEDI: coResultadoTomografiaComputadorizada). |  | `oficial` |
| 23 | `dt_ressonancia` | `date` | não |  | Data em que foi realizada a ressonância magnética (LEDI: dataRealizacaoRessonanciaMagnetica). |  | `oficial` |
| 24 | `st_ressonancia` | `integer` | não |  | Resultado da ressonância magnética (LEDI: coResultadoRessonanciaMagnetica). |  | `oficial` |
| 25 | `nu_uuid_dado_transp` | `character varying(92)` | não |  | Identificador universalmente único da camada de transporte de dados (LEDI: uuidDadoSerializado). |  | `oficial` |
| 26 | `co_dim_tipo_origem_dado_transp` | `bigint` | não | FK → tb_dim_tipo_origem_dado_transp | Código da origem do dado no transporte. Campo co_seq_dim_tp_orgm_dado_transp da tb_dim_tipo_origem_dado_transp. |  | `oficial` |
| 27 | `co_dim_cds_tipo_origem` | `bigint` | não | FK → tb_dim_tipo_origem | Código da origem do dado no transporte. Campo co_seq_dim_tipo_origem da tb_dim_tipo_origem. |  | `oficial` |
| 28 | `co_fat_cidadao_pec` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 29 | `co_fat_cidadao_pec_responsvl` | `bigint` | não | FK → tb_fat_cidadao_pec | Campo co_seq_fat_cidadao_pec da tb_fat_cidadao_pec referente ao responsável. |  | `oficial` |
| 30 | `nu_cpf_cidadao` | `character varying(11)` | não |  | CPF do cidadão (LEDI: cpfCidadao). |  | `oficial` |
| 31 | `nu_cpf_responsavel` | `character varying(11)` | não |  | CPF do responsável pelo cidadão (LEDI: cpfResponsavelFamiliar). |  | `oficial` |
| 32 | `co_dim_just_nao_possui_cpf` | `bigint` | não | FK → tb_dim_just_nao_possui_cpf | Código da justificativa de não possuir CPF. Campo co_seq_dim_just_nao_possui_cpf da tb_dim_just_nao_possui_cpf. |  | `oficial` |
| 33 | `st_nao_possui_cpf` | `integer` | não |  | Indica se o cidadão não possui CPF (LEDI: stCidadoNaoPossuiCpf). |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
