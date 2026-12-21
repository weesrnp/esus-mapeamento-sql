# tb_dim_just_nao_possui_cpf

Tipo: tabela  
Grupo: dimensoes  
Colunas: 4  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de justificativas de ausência de CPF do cidadão, referenciada em 11 tabelas fato.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_just_nao_possui_cpf` | `bigint` | sim | PK | Chave primária sequencial da dimensão de justificativa de ausência de CPF (observação: o comentário nativo do PEC 6.0.2 nesta coluna menciona incorretamente 'tipo sanguíneo'). |  | `inferida` |
| 2 | `nu_identificador` | `character varying(255)` | não |  | Código identificador da justificativa de ausência de CPF. |  | `inferida` |
| 3 | `no_justifica_nao_possui_cpf` | `character varying(255)` | não |  | Descrição da justificativa pela qual o cidadão não possui CPF. |  | `inferida` |
| 4 | `co_ordem` | `integer` | não |  | Ordem de exibição do registro nas listagens. |  | `inferida` |

Referenciada por: `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_atvdd_coletiva_part`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_individual`, `tb_fat_complementar`, `tb_fat_marca_consumo_alimnt`, `tb_fat_proced_atend`, `tb_fat_vacinacao`, `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
