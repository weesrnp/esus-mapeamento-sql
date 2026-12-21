# tb_dim_faixa_etaria

Tipo: tabela  
Grupo: dimensoes  
Colunas: 6  
Fonte: `oficial` (`oficial_bridge_8.7.5`)

> Tabela de dimensão de faixas etárias usada em 13 tabelas fato para estratificação demográfica nos relatórios do PEC.

| # | Coluna | Tipo | Obrigatória | Chave | Descrição | Valores / Notas | Fonte |
|--:|---|---|:-:|---|---|---|---|
| 1 | `co_seq_dim_faixa_etaria` | `bigint` | sim | PK | Chave primária sequencial da dimensão de faixa etária. | 1 = não informado (padrão das dimensões do DW; não confundir com nu_identificador) | `campo` |
| 2 | `nu_identificador` | `character varying(100)` | não |  | Código identificador da faixa etária conforme Anexo 1 da documentação oficial do DW. | '-' = Não informado; 1 = Menos de 01 ano; 2 = 01 ano; 3 = 02 anos; 4 = 03 anos; 5 = 04 anos; 6 = 05 a 09 anos; 7 = 10 a 14 anos; 8 = 15 a 19 anos; 9 = 20 a 24 anos; 10 = 25 a 29 anos; 11 = 30 a 34 anos; 12 = 35 a 39 anos; 13 = 40 a 44 anos; 14 = 45 a 49 anos; 15 = 50 a 54 anos; 16 = 55 a 59 anos; 17 = 60 a 64 anos; 18 = 65 a 69 anos; 19 = 70 a 74 anos; 20 = 75 a 79 anos; 21 = 80 anos ou mais | `oficial` |
| 3 | `ds_faixa_etaria` | `character varying(500)` | não |  | Descrição textual da faixa etária. |  | `oficial` |
| 4 | `ds_filtro` | `character varying(255)` | não |  | Texto normalizado para busca e filtro nos relatórios do PEC. |  | `inferida` |
| 5 | `nu_faixa_inicial_anos` | `integer` | não |  | Limite inferior da faixa etária em anos completos. |  | `inferida` |
| 6 | `nu_faixa_final_anos` | `integer` | não |  | Limite superior da faixa etária em anos completos. |  | `inferida` |

Referenciada por: `tb_fat_atd_ind_procedimentos`, `tb_fat_atend_odonto_exames`, `tb_fat_atend_odonto_proced`, `tb_fat_atendimento_domiciliar`, `tb_fat_atendimento_individual`, `tb_fat_atendimento_odonto`, `tb_fat_avaliacao_elegibilidade`, `tb_fat_cad_individual`, `tb_fat_cuidado_compartilhado`, `tb_fat_marca_consumo_alimnt`, `tb_fat_proced_atend`, `tb_fat_vacinacao`, `tb_fat_visita_domiciliar`

---
Legenda de `Fonte`: `oficial` = `oficial_bridge_8.7.5` (documentação oficial do DW Bridge/UFSC 8.7.5) · `campo` = `nota_campo_pec_6.0.2` (regra confirmada em campo no PEC 6.0.2) · `inferida` = descrição inferida pelo nome, tipo ou uso no esquema.
