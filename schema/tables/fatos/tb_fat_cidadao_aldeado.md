# tb_fat_cidadao_aldeado

Tipo: tabela  
Grupo: fatos  
Colunas: 16  
Fonte: `inferida` (`inferida`)

> Guarda dados complementares de cidadãos indígenas aldeados vinculados ao cadastro individual (FUNAI, aldeia, registro e datas).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_fat_cidadao_aldeado` | `bigint` | sim | PK | Chave primária sequencial do registro complementar de cidadão aldeado. |  | `inferida` |
| 2 | `co_fat_cad_individual` | `bigint` | não | FK → tb_fat_cad_individual | Referência ao cadastro individual do cidadão (tb_fat_cad_individual.co_seq_fat_cad_individual). |  | `inferida` |
| 3 | `no_tradicional` | `character varying(255)` | não |  | Nome tradicional indígena do cidadão. |  | `inferida` |
| 4 | `no_responsavel_legal` | `character varying(255)` | não |  | Nome do responsável legal informado no cadastro. |  | `inferida` |
| 5 | `co_local_ocorrencia_nasc` | `integer` | não |  | Código do local de ocorrência do nascimento. |  | `inferida` |
| 6 | `co_aldeia_nascimento` | `bigint` | não |  | Código da aldeia de nascimento do cidadão. |  | `inferida` |
| 7 | `co_funcao_social` | `integer` | não |  | Código da função social exercida na comunidade. |  | `inferida` |
| 8 | `ds_unidade_funai` | `character varying(255)` | não |  | Descrição da unidade ou coordenação da FUNAI de referência. |  | `inferida` |
| 9 | `nu_livro` | `integer` | não |  | Número do livro de registro administrativo. |  | `inferida` |
| 10 | `nu_folha` | `integer` | não |  | Número da folha no livro de registro administrativo. |  | `inferida` |
| 11 | `nu_cadastro_unico` | `character varying(255)` | não |  | Número de identificação no Cadastro Único. |  | `inferida` |
| 12 | `nu_dne_uf` | `character varying(255)` | não |  | Sigla ou código DNE da UF associada. |  | `inferida` |
| 13 | `co_dim_tempo_reconhecimento` | `bigint` | não | FK → tb_dim_tempo | Data de reconhecimento na aldeia/comunidade (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 14 | `co_dim_tempo_emissao` | `bigint` | não | FK → tb_dim_tempo | Data de emissão do documento/registro (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 15 | `co_dim_tempo_ausencia` | `bigint` | não | FK → tb_dim_tempo | Data de início de ausência da aldeia (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |
| 16 | `co_dim_tempo_retorno` | `bigint` | não | FK → tb_dim_tempo | Data de retorno à aldeia (tb_dim_tempo, formato YYYYMMDD). |  | `inferida` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
