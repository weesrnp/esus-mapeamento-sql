# tb_mrt_saude_bucal

Tipo: tabela  
Grupo: data_marts  
Colunas: 8  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Acompanhamento corrente de saúde bucal para cidadãos com ao menos uma consulta odontológica (st_saude_bucal = 1 em tb_mrt_condicoes_saude). Não possui dt_proxima_expiracao por não usar janela temporal.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_fat_cidadao_pec` | `bigint` | sim | PK | Chave primária. Código identificador do cidadão, correspondente a co_seq_fat_cidadao_pec da tb_fat_cidadao_pec. |  | `oficial` |
| 2 | `dt_primeira_consulta` | `date` | não |  | Data do último atendimento com tipo de consulta 'primeira consulta odontológica programática'. |  | `oficial` |
| 3 | `dt_tratamento_concluido` | `date` | não |  | Data do último atendimento odontológico com conduta 'tratamento concluído'. | MIAOI: tiposEncamOdonto opção 15 - Tratamento concluído. | `oficial` |
| 4 | `dt_ult_trat_rest_atraumatico` | `date` | não |  | Data do último tratamento restaurador atraumático (ART) registrado nos procedimentos do atendimento odontológico. |  | `oficial` |
| 5 | `dt_escovacao_supervisionada_ac` | `date` | não |  | Data da última escovação dental supervisionada registrada em atividade coletiva. |  | `oficial` |
| 6 | `nu_procedimentos_preventivos` | `integer` | não |  | Quantidade de procedimentos odontológicos preventivos realizados. Orientação de higiene bucal é registrada no Plano no PEC, não no odontograma. |  | `oficial` |
| 7 | `nu_exodontias_dentes` | `integer` | não |  | Quantidade de exodontias de dentes permanentes realizadas. |  | `oficial` |
| 8 | `dt_atualizacao` | `timestamp without time zone` | não |  | Data e hora da última atualização do registro no Data Mart. |  | `oficial` |

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
