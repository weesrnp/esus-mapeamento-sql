# tb_mrt_vacina

Tipo: tabela  
Grupo: data_marts  
Colunas: 10  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Aplicações de vacina relevantes para as temáticas gestante/puérpera, pessoa idosa, saúde da mulher e desenvolvimento infantil (um registro por aplicação, N:1 com tb_fat_cidadao_pec). Não é o histórico vacinal completo do cidadão; influenza é limitada aos últimos 12 meses. Não possui dt_atualizacao.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_mrt_vacina` | `bigint` | sim | PK | Chave primária. Código sequencial do registro. |  | `oficial` |
| 2 | `co_fat_cidadao_pec` | `bigint` | sim | FK → tb_fat_cidadao_pec | Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 3 | `nu_identificador_imuno` | `integer` | sim |  | Identificador do imunobiológico, correspondente a nu_identificador da tb_dim_imunobiologico. |  | `oficial` |
| 4 | `no_dose` | `character varying(100)` | não |  | Nome da dose aplicada desnormalizado da tb_dim_dose_imunobiologico (ex.: 'Dose única', '1ª Dose'). |  | `oficial` |
| 5 | `nu_ordem_dose` | `integer` | não |  | Ordem numérica da dose aplicada, usada para ordenação. |  | `oficial` |
| 6 | `dt_vacina_aplicada` | `date` | não |  | Data de aplicação da vacina. |  | `oficial` |
| 7 | `no_imunobiologico` | `character varying(200)` | não |  | Nome do imunobiológico aplicado, desnormalizado da tb_dim_imunobiologico. |  | `oficial` |
| 8 | `sg_imunobiologico` | `character varying(50)` | não |  | Sigla do imunobiológico aplicado, desnormalizada da tb_dim_imunobiologico. |  | `oficial` |
| 9 | `dt_proxima_expiracao` | `date` | não |  | Data em que a aplicação mais antiga sai da janela de relevância (ex.: influenza em 12 meses). Nula quando não há dados na janela. |  | `oficial` |
| 10 | `nu_idade_gestacional_semanas` | `integer` | não |  | Idade gestacional, em semanas completas, na data de aplicação da dTpa durante a gestação (mesma fonte de tb_mrt_gestante_puerpera). Nula para demais imunobiológicos ou sem início da gestação. | Adicionado na 5.6.8. | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
