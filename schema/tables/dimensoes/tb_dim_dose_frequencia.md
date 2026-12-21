# tb_dim_dose_frequencia

Tipo: tabela  
Grupo: dimensoes  
Colunas: 5  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de tipos de periodicidade/frequência da dose na prescrição de medicamentos (atendimento individual e odontológico).

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_dose_frequencia` | `bigint` | sim | PK | Chave primária sequencial da dimensão de frequência da dose. |  | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador do tipo de frequência da dose. |  | `inferida` |
| 3 | `no_dose_frequencia` | `character varying(255)` | não |  | Nome da frequência/periodicidade da dose (observação: o comentário nativo do PEC 6.0.2 nesta coluna está incorreto por cópia de forma farmacêutica). |  | `inferida` |
| 4 | `no_dose_frequencia_filtro` | `character varying(255)` | não |  | Texto normalizado da frequência da dose para busca e filtro. |  | `inferida` |
| 5 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `campo` |

Referenciada por: `tb_fat_atd_ind_medicamentos`, `tb_fat_atend_odonto_medicament`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
